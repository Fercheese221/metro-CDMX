# Afluencia y red del Metro de la Ciudad de México

Proyecto de ciencia de datos sobre el Sistema de Transporte Colectivo (STC) Metro de la CDMX con tres preguntas:

1. **¿Se puede pronosticar la afluencia diaria de cada estación?**
2. **¿Cuánto cambió la afluencia de las estaciones cercanas cuando cerraron la Línea 12 (2021) y la Línea 1 (2022)?**
3. **¿Qué dice la estructura de la red sobre qué estaciones son críticas, y coincide con lo que muestran los datos?**

Las dos primeras forman el proyecto principal. La tercera es una extensión que trata la red como un grafo y contrasta sus predicciones con los efectos medidos en la fase 4.

## Datos

| Fuente | Contenido | Uso |
|---|---|---|
| [Datos Abiertos CDMX: Afluencia diaria del Metro](https://datos.cdmx.gob.mx/dataset/afluencia-diaria-del-metro-cdmx) | Pasajeros por día, estación y línea desde 2010 | Fases 1–4 |
| Datos Abiertos CDMX: estaciones del Metro (capa geográfica) | Coordenadas de cada estación | Mapas y extensión |
| Lista de adyacencia de la red (construida en el proyecto) | Qué estación sigue a cuál en cada línea, y transbordos | Extensión |

Los datos crudos no se suben al repositorio: se descargan con el script de la fase 1.

## Ruta de trabajo

### Proyecto principal

- [ ] **Fase 1. Obtención y limpieza.** Descarga de la afluencia diaria, unificación de nombres de estaciones (acentos, estaciones de transbordo registradas una vez por línea) y tratamiento de huecos por estaciones cerradas.
- [ ] **Fase 2. Análisis exploratorio.** Tendencia de largo plazo, estacionalidad semanal y anual, efecto de la pandemia y concentración de la afluencia por estación y línea.
- [ ] **Fase 3. Pronóstico.** Modelo base ingenuo estacional, SARIMA, Prophet y gradient boosting con variables de calendario. Validación con ventanas temporales que avanzan (no partición aleatoria); métricas MASE y MAPE.
- [ ] **Fase 4. Efecto causal de los cierres.** Línea 12 (2021) y Línea 1 (2022). Los modelos de la fase 3 sirven como contrafactual; contraste con diferencias en diferencias y control sintético.
- [ ] **Fase 5. Conclusiones.** Resumen de resultados, limitaciones y siguientes pasos.

### Extensión: la red como grafo

- [ ] **E1. Construcción y centralidad.** Grafo de estaciones, tramos y transbordos. Grado, intermediación y cercanía. ¿La centralidad topológica explica la afluencia real?
- [ ] **E2. Robustez.** Eliminación aleatoria y dirigida de estaciones (por intermediación y por afluencia): fragmentación y pérdida de eficiencia. Simulación del cierre de la Línea 12 y comparación con lo medido en la fase 4.

## Estructura del repositorio

Las carpetas y archivos se añaden conforme se terminan las fases.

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

Los notebooks se suben con sus salidas para que puedan leerse directamente en GitHub.
