"""Variables de calendario para el pronóstico de la afluencia.

Combina los días feriados oficiales de México (biblioteca `holidays`) con los
días que el análisis exploratorio (fase 2) mostró como atípicos aunque no sean
feriados oficiales: Jueves y Viernes Santo, 2 de noviembre, 24 y 31 de diciembre.
"""
import holidays
import numpy as np
import pandas as pd
from dateutil.easter import easter

# Variables exógenas que usan los modelos
VARIABLES = ["festivo", "festivo_fuerte", "semana_santa", "fin_de_anio",
             "anual_sen1", "anual_cos1", "anual_sen2", "anual_cos2"]


def variables_calendario(fechas):
    """Construye las variables de calendario para un rango de fechas.

    Columnas:
    - dia_semana: 0 = lunes, ..., 6 = domingo.
    - festivo: feriado oficial o día atípico conocido.
    - festivo_fuerte: 1 de enero y 25 de diciembre, con caídas de ~70% (fase 2).
    - semana_santa: del Lunes Santo al Domingo de Pascua.
    - fin_de_anio: del 21 de diciembre al 6 de enero.
    - anual_sen1, anual_cos1, anual_sen2, anual_cos2: términos de Fourier del
      ciclo anual (para modelos sin estacionalidad anual propia).
    """
    fechas = pd.DatetimeIndex(fechas)
    anios = range(fechas.year.min(), fechas.year.max() + 1)
    oficiales = {pd.Timestamp(d) for d in holidays.Mexico(years=anios)}

    pascua = [pd.Timestamp(easter(a)) for a in anios]
    extras = set()
    for p in pascua:
        extras |= {p - pd.Timedelta(days=3), p - pd.Timedelta(days=2)}  # Jueves y Viernes Santo
    for a in anios:
        extras |= {pd.Timestamp(a, 11, 2), pd.Timestamp(a, 12, 24), pd.Timestamp(a, 12, 31)}

    cal = pd.DataFrame(index=fechas)
    cal["dia_semana"] = fechas.day_of_week
    cal["festivo"] = fechas.isin(oficiales | extras)
    cal["festivo_fuerte"] = (fechas.month == 1) & (fechas.day == 1) | (fechas.month == 12) & (fechas.day == 25)
    cal["semana_santa"] = False
    for p in pascua:
        cal.loc[(fechas >= p - pd.Timedelta(days=6)) & (fechas <= p), "semana_santa"] = True
    cal["fin_de_anio"] = (fechas.month == 12) & (fechas.day >= 21) | (fechas.month == 1) & (fechas.day <= 6)

    t = 2 * np.pi * fechas.day_of_year / 365.25
    for k in (1, 2):
        cal[f"anual_sen{k}"] = np.sin(k * t)
        cal[f"anual_cos{k}"] = np.cos(k * t)
    return cal


def festivos_prophet(cal):
    """Convierte las variables de calendario al formato de días especiales de Prophet."""
    tablas = [pd.DataFrame({"holiday": columna, "ds": cal.index[cal[columna]]})
              for columna in ("festivo", "festivo_fuerte", "semana_santa", "fin_de_anio")]
    return pd.concat(tablas, ignore_index=True)
