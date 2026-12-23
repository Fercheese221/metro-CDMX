# Afluencia y red del Metro de la Ciudad de México

Proyecto de ciencia de datos sobre el Sistema de Transporte Colectivo (STC) Metro de la CDMX con tres preguntas:

1. **¿Se puede pronosticar la afluencia diaria de cada estación?**
2. **¿Cuánto cambió la afluencia de las estaciones cercanas cuando cerraron la Línea 12 (2021) y la Línea 1 (2022)?**
3. **¿Qué dice la estructura de la red sobre qué estaciones son críticas, y coincide con lo que muestran los datos?**

Las dos primeras forman el proyecto principal. La tercera es una extensión que trata la red como un grafo y contrasta sus predicciones con los efectos medidos en la fase 4.

## Datos

| Fuente | Contenido | Uso |
|---|---|---|
| [Datos Abiertos CDMX: Afluencia diaria del Metro](https://datos.cdmx.gob.mx/dataset/afluencia-diaria-del-metro-cdmx) | Entradas por día, estación y línea, de enero de 2021 a octubre de 2026 | Fases 1–4 |
| Datos Abiertos CDMX: estaciones del Metro (capa geográfica) | Coordenadas de cada estación | Mapas y extensión |
| Lista de adyacencia de la red (construida en el proyecto) | Qué estación sigue a cuál en cada línea, y transbordos | Extensión |

Los datos crudos no se suben al repositorio: se descargan con `python scripts/descargar_datos.py`.

## Estructura del repositorio

```
metro-cdmx/
├── data/                              # No se sube al repositorio (.gitignore)
│   ├── raw/                           # CSV descargados del portal
│   └── processed/
│       ├── afluencia_limpia.parquet   # Base limpia (fase 1)
│       └── periodos_sin_servicio.csv  # Cierres de más de una semana (fase 1)
├── docs/
│   └── eventos_metro.md               # Cierres y eventos documentados con fuentes
├── notebooks/
│   ├── 01_obtencion_limpieza.ipynb    # Fase 1: diagnóstico y limpieza
│   └── 02_exploracion.ipynb           # Fase 2: análisis exploratorio
│   └── 03_pronostico.ipynb            # Fase 3: pronóstico por línea
│   └── 04a_cierre_l1_oriente.ipynb    # Fase 4: efecto del cierre del tramo oriente de la L1
│   └── 04b_cierre_l9.ipynb            # Fase 4: efecto del cierre del tramo elevado de la L9
│   └── 04c_cierre_l1_poniente.ipynb   # Fase 4: efecto del cierre del tramo poniente de la L1
├── reports/
│   └── figures/                       # Gráficas generadas por los notebooks
├── results/                           # Pronósticos y métricas (fase 3)
├── scripts/
│   └── descargar_datos.py             # Descarga de los datos del portal
├── src/
│   └── metro_cdmx/                    # Funciones compartidas entre notebooks
│       ├── __init__.py
│       ├── graficas.py                # Estilo común de las gráficas
│       └── limpieza.py                # Codificación, nombres y periodos sin servicio
│       └── calendario.py              # Festivos y variables de calendario
│       └── pronostico.py              # Modelos y validación de origen móvil
│       └── causal.py                   # Diferencias en diferencias, control sintético y placebos
├── .gitignore
├── environment.yml
├── pyproject.toml
├── requirements.txt
└── README.md
```

La carpeta `data/` se genera localmente: `raw/` con el script de descarga y `processed/` al ejecutar el notebook de la fase 1. Las figuras de `reports/figures/` sí se incluyen en el repositorio.

## Reproducir el entorno

Con Anaconda:

```bash
conda env create -f environment.yml
conda activate metro-cdmx
```

Sin Anaconda (Python 3.11):

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
```

Los dos comandos se ejecutan desde la raíz del repositorio: además de las dependencias, instalan en modo editable el paquete `metro_cdmx` (carpeta `src/`), que contiene las funciones compartidas entre notebooks.

## Plan de trabajo

**Fase 1. Obtención y limpieza.** Configuración del repositorio (estructura de carpetas, `.gitignore`, dependencias y paquete `metro_cdmx` instalable). Descarga de la afluencia diaria desde el portal de Datos Abiertos mediante su API. Diagnóstico de las bases simple y desglosada: periodo cubierto, nulos, duplicados, codificación y nombres. Reparación de la doble codificación del texto y unificación de las variantes de nombres de líneas y estaciones, verificada con un criterio de éxito (12 líneas, 195 combinaciones de estación y línea, 2,130 días cada una). Identificación de los periodos sin servicio y documentación con fuentes de los cierres detectados (`docs/eventos_metro.md`).

**Fase 2. Análisis exploratorio.** Tendencia de largo plazo y recuperación tras la pandemia (2021–2022), estacionalidad semanal y anual, efecto de días festivos y eventos, y concentración de la afluencia por estación y línea. Revisión de posibles saltos en la serie por el retiro del boleto magnético (2023–2024) y de cambios visibles en estaciones cercanas a los cierres.

**Fase 3. Pronóstico.** Modelo base ingenuo estacional, SARIMA, Prophet y gradient boosting con variables de calendario. Los días sin servicio se excluyen o se tratan como intervenciones, no como demanda nula. Validación con ventanas temporales que avanzan (no partición aleatoria); métricas MASE y MAPE.

**Fase 4. Efecto causal de los cierres.** Cierres y reaperturas escalonados de la Línea 12 (2021–2024) y de la Línea 1 (2022–2025), con fechas tomadas de `docs/eventos_metro.md`. Los modelos de la fase 3 sirven como contrafactual de lo que habría pasado sin el cierre; contraste con diferencias en diferencias y control sintético. Efecto sobre las estaciones cercanas y redistribución de la demanda en la red.

**Fase 5. Documentación final.** Resultados principales con gráficas en este README, limitaciones e instrucciones para reproducir el análisis.

**Extensión: la red como grafo.** Construcción del grafo de la red (estaciones, tramos y transbordos) a partir de una lista de adyacencia hecha en el proyecto y de la capa geográfica de estaciones. Medidas de centralidad (grado, intermediación y cercanía) y comparación con la afluencia real. Análisis de robustez ante la eliminación aleatoria y dirigida de estaciones, y simulación del cierre de la Línea 12 para contrastar lo que predice la topología con lo medido en la fase 4.

## Ruta de trabajo

- [x] **Fase 1. Obtención y limpieza**
  - [x] Estructura de carpetas y `.gitignore`
  - [x] `requirements.txt`, `environment.yml` y `pyproject.toml`
  - [x] `scripts/descargar_datos.py`
  - [x] `src/metro_cdmx/limpieza.py` (codificación, nombres y periodos sin servicio)
  - [x] `notebooks/01_obtencion_limpieza.ipynb`
  - [x] `docs/eventos_metro.md` (cierres documentados con fuentes)
- [x] **Fase 2. Análisis exploratorio**
  - [x] `notebooks/02_exploracion.ipynb`
- [x] **Fase 3. Pronóstico**
  - [x] Variables de calendario y de días sin servicio en `src/metro_cdmx/`
  - [x] Modelo base y esquema de validación con ventanas temporales
  - [x] SARIMA, Prophet y gradient boosting
  - [x] `notebooks/03_pronostico.ipynb`
- [ ] **Fase 4. Efecto causal de los cierres**
  - [x] Definición de intervenciones y grupos de control
  - [x] Diferencias en diferencias y control sintético (`src/metro_cdmx/causal.py`)
  - [x] `notebooks/04a_cierre_l1_oriente.ipynb`: tramo oriente de la Línea 1 (2022–2023)
  - [x] `notebooks/04b_cierre_l9.ipynb`: tramo elevado de la Línea 9 (2023–2024)
  - [x] `notebooks/04c_cierre_l1_poniente.ipynb`: tramo poniente de la Línea 1 (2023–2025)
  - [ ] Otros cierres: Línea 12 (2021–2024)
- [ ] **Fase 5. Documentación final**
  - [ ] Resultados y gráficas en el README
  - [ ] Instrucciones de reproducción
- [ ] **Extensión: la red como grafo**
  - [ ] E1. Lista de adyacencia de la red (tramos y transbordos)
  - [ ] E2. Construcción del grafo con la capa geográfica de estaciones
  - [ ] E3. Centralidad y comparación con la afluencia
  - [ ] E4. Robustez y simulación del cierre de la Línea 12
  - [ ] E5. Documentación


