"""Limpieza de los datos de afluencia del Metro CDMX.

Los nombres de líneas y estaciones del portal tienen dos problemas:

1. Doble codificación: texto UTF-8 que en algún momento se leyó como latin-1
   y se volvió a guardar como UTF-8 ("LÃ­nea" en lugar de "Línea").
2. Convenciones que cambian con el tiempo: con acentos, sin acentos y con
   mayúsculas distintas ("Peñón Viejo", "Peñón viejo", "Peñon viejo").
"""
import re
import unicodedata

import pandas as pd


def reparar_codificacion(texto):
    """Revierte la doble codificación de un texto.

    Si el texto no tiene el error (la reversión falla), se regresa sin cambios,
    así que es seguro aplicarlo a nombres que ya están bien escritos.
    """
    for codificacion in ("latin-1", "cp1252"):
        try:
            return texto.encode(codificacion).decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            continue
    return texto


def clave(texto):
    """Clave de comparación: sin acentos, en minúsculas y sin espacios sobrantes."""
    sin_acentos = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", sin_acentos).strip().lower()


def _puntaje(variante, frecuencia):
    """Criterio para elegir el nombre final entre variantes de un mismo nombre.

    Se prefiere, en este orden: más caracteres acentuados (la versión más
    completa), más mayúsculas ("Peñón Viejo" sobre "Peñón viejo") y mayor
    frecuencia en los datos.
    """
    acentos = sum(not c.isascii() for c in variante)
    mayusculas = sum(c.isupper() for c in variante)
    return acentos, mayusculas, frecuencia


def tabla_normalizacion(nombres):
    """Construye la tabla que lleva cada nombre original a su nombre final.

    Parámetros
    ----------
    nombres : pd.Series
        Columna de nombres tal como viene en los datos (con repeticiones).

    Regresa
    -------
    pd.DataFrame con columnas: original, registros, reparado, clave, final.
    """
    conteo = nombres.value_counts()
    tabla = pd.DataFrame({"original": conteo.index, "registros": conteo.to_numpy()})
    tabla["reparado"] = tabla["original"].map(reparar_codificacion)
    tabla["clave"] = tabla["reparado"].map(clave)

    def elegir_final(grupo):
        por_variante = grupo.groupby("reparado")["registros"].sum()
        return max(por_variante.index, key=lambda v: _puntaje(v, por_variante[v]))

    finales = tabla.groupby("clave")[["reparado", "registros"]].apply(elegir_final)
    tabla["final"] = tabla["clave"].map(finales)
    return tabla.sort_values(["clave", "original"]).reset_index(drop=True)


def periodos_de_ceros(df):
    """Encuentra los periodos consecutivos con afluencia cero por línea y estación.

    Supone que hay un registro por día para cada combinación de línea y estación
    (sin días faltantes), lo que se verifica antes en el notebook.

    Regresa
    -------
    pd.DataFrame con columnas: linea, estacion, inicio, fin, dias.
    """
    d = df.sort_values(["linea", "estacion", "fecha"]).reset_index(drop=True)
    es_cero = d["afluencia"].eq(0)
    cambia_grupo = d[["linea", "estacion"]].ne(d[["linea", "estacion"]].shift()).any(axis=1)
    nuevo_periodo = es_cero.ne(es_cero.shift()) | cambia_grupo
    periodo = nuevo_periodo.cumsum()

    return (
        d[es_cero]
        .groupby(periodo[es_cero])
        .agg(linea=("linea", "first"),
             estacion=("estacion", "first"),
             inicio=("fecha", "min"),
             fin=("fecha", "max"),
             dias=("fecha", "size"))
        .sort_values(["linea", "estacion", "inicio"])
        .reset_index(drop=True)
    )
