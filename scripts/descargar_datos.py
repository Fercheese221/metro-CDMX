"""Descarga los CSV de afluencia diaria del Metro CDMX desde el portal de Datos Abiertos.

Usa la API de CKAN del portal para obtener la lista de recursos del conjunto,
así el script sigue funcionando aunque cambie el nombre del archivo cada mes.

Uso (desde la raíz del repo):
    python scripts/descargar_datos.py
"""
from pathlib import Path

import requests

API = "https://datos.cdmx.gob.mx/api/3/action/package_show"
CONJUNTO = "afluencia-diaria-del-metro-cdmx"
DESTINO = Path(__file__).resolve().parents[1] / "data" / "raw"


def listar_recursos():
    """Regresa la lista de recursos (archivos) del conjunto de datos."""
    r = requests.get(API, params={"id": CONJUNTO}, timeout=30)
    r.raise_for_status()
    return r.json()["result"]["resources"]


def descargar(url, ruta):
    """Descarga un archivo por bloques para no cargarlo entero en memoria."""
    with requests.get(url, stream=True, timeout=120) as r:
        r.raise_for_status()
        with open(ruta, "wb") as f:
            for bloque in r.iter_content(chunk_size=1 << 20):
                f.write(bloque)


def main():
    DESTINO.mkdir(parents=True, exist_ok=True)
    for recurso in listar_recursos():
        if recurso.get("format", "").upper() != "CSV":
            continue
        url = recurso["url"]
        nombre = url.rsplit("/", 1)[-1]
        ruta = DESTINO / nombre
        if ruta.exists():
            print(f"Ya existe, se omite: {nombre}")
            continue
        print(f"Descargando «{recurso['name']}» -> {nombre}")
        descargar(url, ruta)
    print(f"Listo. Archivos en {DESTINO}")


if __name__ == "__main__":
    main()
