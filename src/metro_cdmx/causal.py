"""Métodos para estimar el efecto de un cierre sobre la afluencia de otras estaciones.

Las "unidades" son combinaciones de estación y línea (por ejemplo, Pantitlán por la
Línea A). Las unidades tratadas son las que pudieron recibir demanda desplazada por un
cierre; las de control, las que no tenían relación con él.
"""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy.optimize import minimize


# ---------------------------------------------------------------------------
# Preparación de los datos
# ---------------------------------------------------------------------------

def nombre_unidad(estacion, linea):
    """Nombre corto de una unidad: 'Pantitlán (LA)'."""
    return f"{estacion} ({linea.replace('Línea ', 'L')})"


def panel_unidades(afluencia, unidades, frecuencia, inicio, fin, excluir_fechas=None, min_dias=1):
    """Afluencia media diaria por unidad y periodo (mes o semana), solo en días con servicio.

    Parámetros
    ----------
    afluencia : base limpia de la fase 1.
    unidades : lista de pares (estacion, linea).
    frecuencia : "MS" (mensual) o "W-MON" (semanas que empiezan en lunes).
    excluir_fechas : fechas que no se usan (por ejemplo, festivos).
    min_dias : mínimo de días con datos para calcular la media de un periodo. Sirve para
        descartar semanas a las que, al excluir fechas, les quedan pocos días: su media
        dependería de qué días de la semana quedaron.

    Regresa un DataFrame periodo × unidad.
    """
    d = afluencia[(afluencia["fecha"] >= inicio) & (afluencia["fecha"] <= fin) & afluencia["en_servicio"]]
    if excluir_fechas is not None:
        d = d[~d["fecha"].isin(excluir_fechas)]
    pares = pd.MultiIndex.from_tuples(unidades, names=["estacion", "linea"])
    d = d.set_index(["estacion", "linea"])
    d = d[d.index.isin(pares)].reset_index()
    d["unidad"] = [nombre_unidad(e, l) for e, l in zip(d["estacion"], d["linea"])]
    diaria = d.pivot_table(index="fecha", columns="unidad", values="afluencia", observed=True)
    agrupada = diaria.resample(frecuencia, label="left", closed="left")
    return agrupada.mean().where(agrupada.count() >= min_dias)


def a_formato_largo(panel, tratadas):
    """Convierte un panel periodo × unidad a formato largo, con logaritmo y grupo."""
    largo = panel.stack().rename("afluencia").reset_index()
    largo.columns = ["periodo", "unidad", "afluencia"]
    largo = largo[largo["afluencia"] > 0].dropna(subset=["afluencia"])  # periodos sin servicio
    largo["log_afluencia"] = np.log(largo["afluencia"])
    largo["tratada"] = largo["unidad"].isin(tratadas).astype(int)
    return largo


# ---------------------------------------------------------------------------
# Diferencias en diferencias
# ---------------------------------------------------------------------------

def estudio_eventos(largo, fecha_evento, referencia=-1, frecuencia="M"):
    """Estudio de eventos: efecto del grupo tratado en cada periodo relativo al evento.

    Modelo: log(afluencia) = efecto fijo de unidad + efecto fijo de periodo
                             + suma_k beta_k · tratada · [periodo relativo = k]
    El periodo de referencia (por defecto, el anterior al evento) tiene beta = 0.
    Errores estándar agrupados por unidad.

    frecuencia : "M" si los periodos son meses, "W" si son semanas que empiezan en
    lunes. El periodo k = 0 es el que contiene la fecha del evento.

    Regresa una tabla con k, el coeficiente, su intervalo de confianza al 95% y el
    efecto en porcentaje.
    """
    datos = largo.copy()
    if frecuencia == "M":
        evento = pd.Timestamp(fecha_evento).to_period("M")
        datos["k"] = (datos["periodo"].dt.to_period("M") - evento).apply(lambda x: x.n)
    else:
        fecha = pd.Timestamp(fecha_evento)
        inicio_semana = fecha - pd.Timedelta(days=fecha.day_of_week)
        datos["k"] = (datos["periodo"] - inicio_semana).dt.days // 7
    columnas = []
    for k in sorted(datos["k"].unique()):
        if k == referencia:
            continue
        nombre = f"k_{'m' if k < 0 else 'p'}{abs(k)}"
        datos[nombre] = ((datos["k"] == k) & (datos["tratada"] == 1)).astype(int)
        columnas.append((k, nombre))

    formula = "log_afluencia ~ C(unidad) + C(periodo) + " + " + ".join(n for _, n in columnas)
    grupos = datos["unidad"].astype("category").cat.codes
    ajuste = smf.ols(formula, data=datos).fit(cov_type="cluster", cov_kwds={"groups": grupos})

    intervalos = ajuste.conf_int()
    tabla = pd.DataFrame([{
        "k": k, "coeficiente": ajuste.params[n],
        "ic_inf": intervalos.loc[n, 0], "ic_sup": intervalos.loc[n, 1],
        "p_valor": ajuste.pvalues[n],
    } for k, n in columnas])
    tabla = pd.concat([tabla, pd.DataFrame([{"k": referencia, "coeficiente": 0.0, "ic_inf": 0.0,
                                             "ic_sup": 0.0, "p_valor": np.nan}])])
    tabla = tabla.sort_values("k").reset_index(drop=True)
    tabla["efecto (%)"] = 100 * (np.exp(tabla["coeficiente"]) - 1)
    tabla["ic_inf (%)"] = 100 * (np.exp(tabla["ic_inf"]) - 1)
    tabla["ic_sup (%)"] = 100 * (np.exp(tabla["ic_sup"]) - 1)

    previos = [n for k, n in columnas if k < referencia]
    prueba_previa = ajuste.f_test(" = 0, ".join(previos) + " = 0") if previos else None
    return tabla, prueba_previa


def diferencias_en_diferencias(largo, inicio_post, fin_post=None, excluir=None):
    """Efecto promedio: log(afluencia) = unidad + periodo + beta · tratada · después.

    Parámetros
    ----------
    inicio_post, fin_post : periodo "después" (los anteriores a inicio_post son "antes").
    excluir : periodos que no se usan (por ejemplo, un mes de transición).

    Regresa un diccionario con beta, su intervalo al 95%, el efecto en %, el p-valor y
    el número de unidades tratadas y de control.
    """
    datos = largo.copy()
    if excluir is not None:
        datos = datos[~datos["periodo"].isin(pd.DatetimeIndex(excluir))]
    if fin_post is not None:
        datos = datos[datos["periodo"] <= pd.Timestamp(fin_post)]
    datos["despues"] = (datos["periodo"] >= pd.Timestamp(inicio_post)).astype(int)
    datos["tratada_despues"] = datos["tratada"] * datos["despues"]

    grupos = datos["unidad"].astype("category").cat.codes
    ajuste = smf.ols("log_afluencia ~ C(unidad) + C(periodo) + tratada_despues", data=datos).fit(
        cov_type="cluster", cov_kwds={"groups": grupos})
    beta = ajuste.params["tratada_despues"]
    inf, sup = ajuste.conf_int().loc["tratada_despues"]
    return {
        "efecto (%)": 100 * (np.exp(beta) - 1),
        "ic_inf (%)": 100 * (np.exp(inf) - 1),
        "ic_sup (%)": 100 * (np.exp(sup) - 1),
        "p_valor": ajuste.pvalues["tratada_despues"],
        "unidades tratadas": datos.loc[datos["tratada"] == 1, "unidad"].nunique(),
        "unidades de control": datos.loc[datos["tratada"] == 0, "unidad"].nunique(),
    }

def diferencias_en_diferencias_fases(largo, fases):
    """Efecto por fase de un evento escalonado.

    Modelo: log(afluencia) = unidad + periodo + suma_j beta_j · tratada · [fase j]

    Parámetros
    ----------
    fases : diccionario ordenado {nombre: (inicio, fin)}. Los periodos anteriores al
        inicio de la primera fase son el periodo previo; los que no caen en el previo ni
        en ninguna fase (por ejemplo, días de transición) no se usan.

    Una fase sin observaciones de las unidades tratadas (por ejemplo, porque la estación
    estaba cerrada) no se estima. Regresa una tabla con una fila por fase.
    """
    datos = largo.copy()
    primera = min(pd.Timestamp(inicio) for inicio, _ in fases.values())
    datos["fase"] = np.where(datos["periodo"] < primera, "previo", None)
    for nombre, (inicio, fin) in fases.items():
        en_fase = (datos["periodo"] >= pd.Timestamp(inicio)) & (datos["periodo"] <= pd.Timestamp(fin))
        datos.loc[en_fase, "fase"] = nombre
    datos = datos[datos["fase"].notna()].copy()

    columnas = {}
    for i, nombre in enumerate(fases):
        columna = f"tratada_fase_{i}"
        datos[columna] = ((datos["fase"] == nombre) & (datos["tratada"] == 1)).astype(int)
        if datos[columna].sum() > 0:
            columnas[nombre] = columna

    grupos = datos["unidad"].astype("category").cat.codes
    ajuste = smf.ols("log_afluencia ~ C(unidad) + C(periodo) + " + " + ".join(columnas.values()),
                     data=datos).fit(cov_type="cluster", cov_kwds={"groups": grupos})
    intervalos = ajuste.conf_int()
    filas = {}
    for nombre in fases:
        if nombre not in columnas:
            filas[nombre] = {"efecto (%)": np.nan, "ic_inf (%)": np.nan, "ic_sup (%)": np.nan, "p_valor": np.nan}
            continue
        c = columnas[nombre]
        filas[nombre] = {
            "efecto (%)": 100 * (np.exp(ajuste.params[c]) - 1),
            "ic_inf (%)": 100 * (np.exp(intervalos.loc[c, 0]) - 1),
            "ic_sup (%)": 100 * (np.exp(intervalos.loc[c, 1]) - 1),
            "p_valor": ajuste.pvalues[c],
        }
    return pd.DataFrame(filas).T


# ---------------------------------------------------------------------------
# Control sintético
# ---------------------------------------------------------------------------

def normalizar(panel, antes):
    """Divide cada serie entre su media en el periodo previo (100 = nivel previo promedio)."""
    return 100 * panel / panel.loc[antes].mean()


def control_sintetico(tratada, donantes, antes):
    """Pesos no negativos que suman 1 y minimizan el error cuadrático en el periodo previo.

    Parámetros
    ----------
    tratada : Serie (periodo) de la unidad tratada, normalizada.
    donantes : DataFrame (periodo × unidad de control), normalizado.
    antes : máscara booleana o índice del periodo previo.

    Regresa (pesos, serie sintética).
    """
    y = tratada.loc[antes].to_numpy()
    X = donantes.loc[antes].to_numpy()
    n = X.shape[1]
    resultado = minimize(lambda w: np.mean((y - X @ w) ** 2), np.full(n, 1 / n), method="SLSQP",
                         bounds=[(0, 1)] * n,
                         constraints={"type": "eq", "fun": lambda w: w.sum() - 1},
                         options={"maxiter": 500, "ftol": 1e-10})
    pesos = pd.Series(resultado.x, index=donantes.columns)
    sintetica = pd.Series(donantes.to_numpy() @ resultado.x, index=donantes.index)
    return pesos, sintetica


def resumen_sintetico(real, sintetica, antes, despues):
    """Ajuste previo (RMSPE) y efecto posterior de un control sintético."""
    rmspe_antes = np.sqrt(np.mean((real[antes] - sintetica[antes]) ** 2))
    rmspe_despues = np.sqrt(np.mean((real[despues] - sintetica[despues]) ** 2))
    efecto = 100 * (real[despues].mean() / sintetica[despues].mean() - 1)
    return {"RMSPE antes": rmspe_antes, "RMSPE después": rmspe_despues,
            "razón después/antes": rmspe_despues / rmspe_antes, "efecto (%)": efecto}


def placebos(donantes, antes, despues):
    """Aplica el control sintético a cada donante como si fuera la unidad tratada.

    Sirve para la inferencia: si el efecto de una unidad tratada es real, su razón de
    RMSPE (después / antes) debería ser mayor que la de casi todos los placebos.
    """
    filas = []
    for unidad in donantes.columns:
        _, sintetica = control_sintetico(donantes[unidad], donantes.drop(columns=unidad), antes)
        fila = resumen_sintetico(donantes[unidad], sintetica, antes, despues)
        fila["unidad"] = unidad
        filas.append(fila)
    return pd.DataFrame(filas).set_index("unidad")


def p_valor_placebo(razon, razones_placebo):
    """Proporción de unidades (placebos más la tratada) con una razón al menos tan grande."""
    return (1 + (razones_placebo >= razon).sum()) / (1 + len(razones_placebo))