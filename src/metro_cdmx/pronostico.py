"""Modelos de pronóstico y validación de origen móvil.

Cada modelo por línea recibe la serie de entrenamiento de una línea (con NaN en
los días sin servicio completo), las variables de calendario y las fechas a
pronosticar, y regresa una Serie con el pronóstico. El modelo global (gradient
boosting) recibe todas las líneas a la vez.
"""
import logging
import time
import warnings

import numpy as np
import pandas as pd

from metro_cdmx.calendario import VARIABLES, festivos_prophet

HORIZONTE = 28
SEMILLA = 42


# ---------------------------------------------------------------------------
# Esquema de validación
# ---------------------------------------------------------------------------

def origenes(inicio, fin, horizonte=HORIZONTE):
    """Fechas de origen cada `horizonte` días, cuya ventana completa cabe antes de `fin`."""
    salida, t = [], pd.Timestamp(inicio)
    while t + pd.Timedelta(days=horizonte - 1) <= pd.Timestamp(fin):
        salida.append(t)
        t += pd.Timedelta(days=horizonte)
    return salida


# ---------------------------------------------------------------------------
# Modelos por línea
# ---------------------------------------------------------------------------

def naive_estacional(y, cal, fechas):
    """Repite el último valor observado de cada día de la semana."""
    observada = y.dropna()
    ultimo = observada.groupby(observada.index.day_of_week).last()
    return pd.Series(fechas.day_of_week.map(ultimo).astype(float), index=fechas)


def sarima(y, cal, fechas):
    """SARIMA(1,0,1)(1,1,1)_7 sobre el logaritmo, con festivos y ciclo anual como regresores."""
    from statsmodels.tsa.statespace.sarimax import SARIMAX

    y = y.loc[y.first_valid_index():].asfreq("D")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        ajuste = SARIMAX(np.log(y), exog=cal.loc[y.index, VARIABLES].astype(float),
                         order=(1, 0, 1), seasonal_order=(1, 1, 1, 7)).fit(disp=False, maxiter=50)
        pred = ajuste.get_forecast(len(fechas), exog=cal.loc[fechas, VARIABLES].astype(float)).predicted_mean
    return pd.Series(np.exp(np.asarray(pred)), index=fechas)


def prophet(y, cal, fechas):
    """Prophet sobre el logaritmo, con estacionalidad semanal y anual y días especiales."""
    from prophet import Prophet

    logging.getLogger("cmdstanpy").setLevel(logging.WARNING)
    logging.getLogger("prophet").setLevel(logging.WARNING)
    datos = pd.DataFrame({"ds": y.index, "y": np.log(y.to_numpy())}).dropna()
    modelo = Prophet(yearly_seasonality=True, weekly_seasonality=True, daily_seasonality=False,
                     holidays=festivos_prophet(cal))
    modelo.fit(datos)
    pred = modelo.predict(pd.DataFrame({"ds": fechas}))["yhat"].to_numpy()
    return pd.Series(np.exp(pred), index=fechas)


# ---------------------------------------------------------------------------
# Modelo global: gradient boosting
# ---------------------------------------------------------------------------

def _variables_gbm(series, cal):
    """Tabla larga (fecha, línea) con variables de calendario y rezagos de al menos 28 días.

    Los rezagos de 28 días o más garantizan que, para cualquier día del horizonte,
    solo se use información anterior al origen del pronóstico.

    Para calcular los rezagos, los días sin servicio completo se rellenan con el último
    valor observado del mismo día de la semana (hasta 4 semanas atrás). Así, un cierre
    corto (por ejemplo, de Zócalo/Tenochtitlan) no deja vacíos los rezagos de las semanas
    siguientes; los cierres largos siguen vacíos. El objetivo `y` no se rellena.
    """
    log_series = np.log(series)
    partes = []
    for linea in series.columns:
        y = log_series[linea]
        rellena = y.groupby(y.index.day_of_week).ffill(limit=4)
        tabla = pd.DataFrame({
            "y": y,
            "lag_28": rellena.shift(28),
            "lag_35": rellena.shift(35),
            "lag_42": rellena.shift(42),
            "lag_364": rellena.shift(364),
            "media_28": rellena.shift(28).rolling(28, min_periods=14).mean(),
        })
        tabla["linea"] = linea
        partes.append(tabla.join(cal))
    datos = pd.concat(partes)
    datos["linea"] = pd.Categorical(datos["linea"], categories=list(series.columns))
    datos["dia_del_anio"] = datos.index.day_of_year
    datos["mes"] = datos.index.month
    return datos


def gradient_boosting(series, cal, fechas, inicio):
    """LightGBM global para todas las líneas; regresa un DataFrame fecha × línea."""
    import lightgbm as lgb

    historia = series.loc[:fechas[0] - pd.Timedelta(days=1)]
    completa = historia.reindex(historia.index.union(fechas))
    datos = _variables_gbm(completa, cal)
    columnas = [c for c in datos.columns if c != "y"]

    entrenamiento = datos[(datos.index >= pd.Timestamp(inicio)) & (datos.index < fechas[0]) & datos["y"].notna()]
    modelo = lgb.LGBMRegressor(n_estimators=600, learning_rate=0.03, num_leaves=31,
                               min_child_samples=20, subsample=0.8, subsample_freq=1,
                               colsample_bytree=0.8, random_state=SEMILLA, verbose=-1)
    modelo.fit(entrenamiento[columnas], entrenamiento["y"])

    prediccion = datos[datos.index.isin(fechas)].copy()
    prediccion["pronostico"] = np.exp(modelo.predict(prediccion[columnas]))
    return prediccion.pivot_table(index=prediccion.index, columns="linea",
                                  values="pronostico", observed=False)


# ---------------------------------------------------------------------------
# Validación de origen móvil y métricas
# ---------------------------------------------------------------------------

MODELOS_POR_LINEA = {"Naive estacional": naive_estacional, "SARIMA": sarima, "Prophet": prophet}
MODELOS_GLOBALES = {"Gradient boosting": gradient_boosting}


def validar(series, cal, lista_origenes, inicio="2022-01-01", horizonte=HORIZONTE,
            modelos_por_linea=None, modelos_globales=None, minimo_dias=90):
    """Pronostica cada ventana de `horizonte` días desde cada origen, con todos los modelos.

    Regresa una tabla larga con: modelo, linea, origen, fecha, h, real, pronostico y
    escala (error medio del naive estacional de un paso en el entrenamiento, para el MASE).
    Las ventanas en que una línea no tiene ningún día evaluable se omiten.
    """
    modelos_por_linea = MODELOS_POR_LINEA if modelos_por_linea is None else modelos_por_linea
    modelos_globales = MODELOS_GLOBALES if modelos_globales is None else modelos_globales
    filas, fallas = [], []

    for numero, origen in enumerate(lista_origenes, start=1):
        reloj = time.time()
        fechas = pd.date_range(origen, periods=horizonte, freq="D")
        entrenamiento = series.loc[inicio: origen - pd.Timedelta(days=1)]
        reales = series.reindex(fechas)

        pronosticos = {}
        for nombre, funcion in modelos_globales.items():
            pronosticos[nombre] = funcion(series, cal, fechas, inicio)

        for linea in series.columns:
            y = entrenamiento[linea]
            recientes = y.loc[origen - pd.Timedelta(days=365):].notna().sum()
            if reales[linea].isna().all() or recientes < minimo_dias:
                continue
            escala = (y - y.shift(7)).abs().mean()
            for nombre, funcion in modelos_por_linea.items():
                try:
                    pred = funcion(y, cal, fechas)
                except Exception as error:  # un ajuste fallido no detiene la validación
                    fallas.append((nombre, linea, origen, str(error)[:80]))
                    pred = pd.Series(np.nan, index=fechas)
                pronosticos.setdefault(nombre, pd.DataFrame(index=fechas))[linea] = pred
            for nombre, tabla in pronosticos.items():
                if linea not in tabla:
                    continue
                filas.append(pd.DataFrame({
                    "modelo": nombre, "linea": linea, "origen": origen, "fecha": fechas,
                    "h": np.arange(1, horizonte + 1), "real": reales[linea].to_numpy(),
                    "pronostico": tabla[linea].to_numpy(), "escala": escala,
                }))
        print(f"Origen {numero}/{len(lista_origenes)} ({origen.date()}): {time.time() - reloj:.0f} s")

    if fallas:
        print(f"\n{len(fallas)} ajustes fallaron (se registran como NaN):")
        for falla in fallas[:10]:
            print("  ", falla)
    return pd.concat(filas, ignore_index=True)


def metricas(resultados, por=("modelo", "linea")):
    """MASE y MAPE sobre los días evaluables (con valor real y pronóstico)."""
    r = resultados.dropna(subset=["real", "pronostico"])
    error = (r["real"] - r["pronostico"]).abs()
    r = r.assign(error_escalado=error / r["escala"], error_porcentual=100 * error / r["real"])
    return r.groupby(list(por)).agg(MASE=("error_escalado", "mean"),
                                    MAPE=("error_porcentual", "mean"),
                                    dias=("error_escalado", "size"))
