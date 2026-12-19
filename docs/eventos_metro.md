# Eventos que afectaron el servicio del Metro (2021–2026)

Este documento registra los cierres detectados en los datos de afluencia (notebook `01_obtencion_limpieza.ipynb`, sección 13) y los contrasta con fuentes periodísticas. Sirve de referencia para definir las intervenciones del análisis causal (fase 4) y para interpretar valores atípicos en el pronóstico (fase 3).

**Convenciones**

- **Fechas oficiales:** las que reportan las fuentes. "Reapertura" es el primer día con servicio.
- **En los datos:** primer y último día con afluencia cero según `periodos_sin_servicio.csv`. Si la reapertura ocurrió a media jornada, ese día puede aparecer con afluencia baja pero distinta de cero.

## Resumen

| # | Evento | Estaciones afectadas | Cierre oficial | Reapertura oficial | En los datos (ceros) |
|---|---|---|---|---|---|
| 1 | Incendio del Puesto Central de Control | Líneas 4, 5 y 6 completas | 9 ene 2021 | 12 ene 2021 | 9 – 11 ene 2021 |
| 1 | | Línea 1 completa | 9 ene 2021 | 25 ene 2021 | 9 – 24 ene 2021 |
| 1 | | Línea 3 completa | 9 ene 2021 | 1 feb 2021 | 9 – 31 ene 2021 |
| 1 | | Línea 2 completa | 9 ene 2021 | 8 feb 2021 | 9 ene – 7 feb 2021 |
| 2 | Renivelación de vías, Línea 9 | Pantitlán, Puebla, Ciudad Deportiva | 27 mar 2021 | 12 abr 2021 (anunciada) | 27 mar – 6 abr 2021 ⚠️ |
| 3 | Colapso de la Línea 12 | Las 20 estaciones | 3 may 2021 (noche) | — | desde 4 may 2021 |
| 3 | Reapertura, tramo subterráneo | Mixcoac – Atlalilco (9) | | 15 ene 2023 | hasta 14 ene 2023 |
| 3 | Reapertura, primer tramo elevado | Culhuacán – Periférico Oriente (5) | | 15 jul 2023 | hasta 15 jul 2023 |
| 3 | Reapertura total | Tezonco – Tláhuac (6) | | 30 ene 2024 | hasta 9 – 17 ene 2024, intermitente hasta el 29 ⚠️ |
| 4 | Modernización de la Línea 1, tramo I | Pantitlán – Pino Suárez (10) | 11 jul 2022 | 29 oct 2023 | 11 jul 2022 – 28 oct 2023 |
| 4 | | Isabel la Católica, Salto del Agua | 9 – 11 jul 2022 | 13 sep 2024 | 9 jul 2022 – 12 sep 2024 ⚠️ |
| 4 | Modernización de la Línea 1, tramo II | Balderas | 9 – 10 nov 2023 | 13 sep 2024 | 10 nov 2023 – 12 sep 2024 |
| 4 | | Cuauhtémoc, Insurgentes, Sevilla, Chapultepec | 9 – 10 nov 2023 | 23 abr 2025 | 10 nov 2023 – 22 abr 2025 |
| 4 | | Juanacatlán, Tacubaya, Observatorio | 9 – 10 nov 2023 | 16 nov 2025 | hasta 15 nov 2025 (Tacubaya: 10 nov) ⚠️ |
| 5 | Renivelación del tramo elevado, Línea 9 | Pantitlán, Puebla, Ciudad Deportiva | 17 dic 2023 | 10 sep 2024 | 17 dic 2023 – 9 sep 2024 (Ciudad Deportiva: desde 30 dic) ⚠️ |
| 6 | Remodelación de Auditorio, Línea 7 | Auditorio | 28 dic 2025 | 18 may 2026 | 28 dic 2025 – 17 may 2026 |
| 7 | Remodelación de la Línea 2 (rumbo al Mundial 2026) | Viaducto, Chabacano, San Antonio Abad | desde 9 feb 2026: cierre total los domingos | — | domingos desde el 15 feb 2026 |
| 7 | | San Antonio Abad | mediados de mar 2026 | — | 15 mar – 6 jun 2026 |
| 7 | | Portales, Nativitas | 30 abr 2026 (22:00) | — | 1 may – 9/10 jun 2026 |
| 7 | | Chabacano, Viaducto | 1 – 3 may y 29 may – 3 jun 2026 | 4 jun 2026 | Viaducto 30 may – 3 jun; Chabacano 30 may – 22 jun ⚠️ |
| 8 | Cierres de Zócalo/Tenochtitlan por concentraciones | Zócalo/Tenochtitlan | varios | varios | decenas de periodos de 1 a 47 días |
| 9 | Retiro del boleto magnético | Todas | 2 sep 2023 (Líneas 4 y 6) | — | último día con boleto en las líneas 2 y 3: 19 abr 2024 |

⚠️ = diferencia entre los datos y las fuentes; ver la sección *Discrepancias*.

## Detalle y fuentes

### 1. Incendio del Puesto Central de Control (enero de 2021)

El 9 de enero de 2021 un incendio en el edificio del Puesto Central de Control, en el Centro Histórico, dejó sin servicio las líneas 1 a 6. Las líneas 4, 5 y 6 reanudaron el 12 de enero. Las líneas 1, 3 y 2 reabrieron de forma escalonada el 25 de enero, el 1 de febrero y el 8 de febrero.

- Infobae (24 ene 2021): [La Línea 1 restablecerá el servicio este lunes 25 de enero](https://www.infobae.com/america/mexico/2021/01/24/metro-cdmx-la-linea-1-restablecera-el-servicio-este-lunes-25-de-enero/)
- Expansión (9 ene 2022): [A un año del incendio, las líneas 1, 2 y 3 operan al 60%](https://politica.expansion.mx/cdmx/2022/01/09/voces-un-ano-incendio-cerebro-metro-lineas-1-2-y-3-al-60)

### 2. Línea 9, renivelación de vías (marzo – abril de 2021)

Cierre de Ciudad Deportiva, Puebla y Pantitlán por mantenimiento del cajón de vías, anunciado del 27 de marzo al 11 de abril de 2021, con reapertura prevista el 12 de abril.

- La Razón: [Ciudad Deportiva, Puebla y Pantitlán, cerradas del 27 de marzo al 11 de abril](https://www.razon.com.mx/ciudad/metro-cdmx-27-marzo-11-abril-cerradas-cd-deportiva-puebla-pantitlan-l9-427507)
- UnoTV: [Cerrarán estas estaciones de Línea 9 del Metro en estas fechas](https://www.unotv.com/estados/ciudad-de-mexico/metro-cdmx-del-27-de-marzo-al-11-de-abril-cierre-en-estas-estaciones-de-la-linea-9/)

### 3. Colapso y reapertura de la Línea 12 (2021 – 2024)

El 3 de mayo de 2021 colapsó el tramo elevado entre Olivos y Tezonco. La línea reabrió en tres etapas: el tramo subterráneo (Mixcoac – Atlalilco, 9 estaciones) el 15 de enero de 2023; cinco estaciones elevadas (Culhuacán, San Andrés Tomatlán, Lomas Estrella, Calle 11 y Periférico Oriente) el 15 de julio de 2023; y el resto del tramo elevado (Tezonco – Tláhuac) el 30 de enero de 2024.

- SDP Noticias (15 ene 2023): [Reapertura del tramo subterráneo de la Línea 12](https://www.sdpnoticias.com/estados/cdmx/a-que-hora-abre-la-linea-12-del-metro-cdmx-sigue-la-reapertura-de-un-tramo-en-vivo-hoy-15-de-enero/)
- La Crónica: [Línea 12 del Metro abre en su totalidad a 3 años del colapso](https://www.cronica.com.mx/metropoli/linea-12-metro-abre-totalidad-3-anos-colapso.html)
- N+ (30 ene 2024): [Reabren tramo elevado de Línea 12 del Metro tras casi 3 años cerrado](https://www.nmas.com.mx/ciudad-de-mexico/linea-12-metro-reapertura-tramo-elevado-empieza-funcionar-hoy-30-de-enero-2024/)

### 4. Modernización de la Línea 1 (2022 – 2025)

- **11 jul 2022:** cierre del tramo Pantitlán – Salto del Agua.
- **29 oct 2023:** reapertura de Pantitlán – Pino Suárez. Isabel la Católica abre solo para descenso; Salto del Agua sigue cerrada.
- **9 nov 2023:** inicia la intervención del tramo Balderas – Observatorio.
- **13 sep 2024:** reabren Isabel la Católica, Salto del Agua y Balderas.
- **23 abr 2025:** reabre Cuauhtémoc – Chapultepec.
- **16 nov 2025:** reabren Juanacatlán, Tacubaya y Observatorio; la línea opera completa.

Fuentes:

- Infobae (23 abr 2025): [Cronología de la modernización de la Línea 1](https://www.infobae.com/mexico/2025/04/23/linea-1-del-metro-cdmx-abre-tramo-cuauhtemoc-chapultepec-a-partir-de-esta-hora-dara-servicio/)
- Expansión (29 oct 2023): [Reabren tramo de la Línea 1](https://politica.expansion.mx/cdmx/2023/10/29/reabren-tramo-de-la-linea-1-del-metro-de-la-cdmx)
- N+ (13 sep 2024): [Reabre tramo Balderas – Isabel la Católica](https://www.nmas.com.mx/ciudad-de-mexico/reabren-linea-1-metro-cdmx-estaciones-balderas-salto-del-agua-ya-funcionan-remodelacion/)
- N+ (17 nov 2025): [Cronología y reapertura total de la Línea 1](https://www.nmas.com.mx/ciudad-de-mexico/sociedad/ya-abrieron-todas-estaciones-linea-1-metro-cdmx-hoy-17-de-noviembre-2025-servicio-en-rosa/)
- Chilango (16 nov 2025): [Línea 1 del Metro abre hasta Observatorio](https://www.chilango.com/noticias/linea-1-del-metro-abre-hasta-observatorio-asi-lucen-estaciones-tiempos-recorrido/)

### 5. Línea 9, renivelación del tramo elevado (diciembre de 2023 – septiembre de 2024)

Cierre de Pantitlán, Puebla y Ciudad Deportiva desde el 17 de diciembre de 2023 por hundimiento diferencial del tramo elevado. Estaba previsto por cinco meses; reabrió el 10 de septiembre de 2024.

- Chilango: [Línea 9 del Metro ya reabrió hasta Pantitlán](https://www.chilango.com/noticias/transporte/linea-9-del-metro-reabre-hasta-pantitlan/amp/)
- Expansión (10 sep 2024): [Reapertura de la Línea 9 del Metro](https://politica.expansion.mx/cdmx/2024/09/10/reapertura-linea-9-del-metro)

### 6. Línea 7, estación Auditorio (diciembre de 2025 – mayo de 2026)

Cerrada desde el 28 de diciembre de 2025 por trabajos de remodelación previos al Mundial 2026; reabrió el lunes 18 de mayo de 2026. Durante el cierre los trenes pasaban sin detenerse.

- Milenio: [Reabren la estación Auditorio de la Línea 7 tras 5 meses](https://amp.milenio.com/comunidad/reabren-la-estacion-auditorio-de-la-linea-7)
- Chilango: [Metro de CDMX cierra estación Auditorio hasta nuevo aviso](https://www.chilango.com/noticias/transporte/metro-auditorio-de-cdmx-cierra-hasta-nuevo-aviso-asi-operara-la-linea-7/amp/)

### 7. Remodelación de la Línea 2 (2026)

Obras en 16 estaciones del tramo Tasqueña – Zócalo, iniciadas el 9 de febrero de 2026 como parte de la preparación para el Mundial. En la primera etapa, Viaducto, Chabacano y San Antonio Abad cerraban parcialmente entre semana y totalmente los domingos. San Antonio Abad cerró por completo a mediados de marzo; Portales y Nativitas, desde la noche del 30 de abril. Chabacano y Viaducto cerraron del 1 al 3 de mayo y del 29 de mayo al 3 de junio, con la línea dividida en dos circuitos.

- Chilango: [Anuncian remodelación de la Línea 2 en 2026](https://www.chilango.com/noticias/linea-2-metro-cdmx-remodelacion-2026-estaciones-cerradas-horarios-fecha/)
- Excélsior: [Anuncian cierre de Metro Nativitas y Portales hasta nuevo aviso](https://www.excelsior.com.mx/ciudad-de-mexico/anuncian-cierre-metro-nativitas-y-portales-cdmx-hasta-nuevo-aviso)
- La Crónica (29 may 2026): [L2 opera con cierres parciales y servicio dividido hasta junio](https://www.cronica.com.mx/metropoli/2026/05/29/l2-del-metro-opera-con-cierres-parciales-y-servicio-dividido-hasta-junio-por-obras-en-calzada-de-tlalpan/)
- La Jornada (18 may 2026): [Obras en la Línea 2 a 24 días del Mundial](https://www.jornada.com.mx/2026/05/18/capital/037n3cap)

No se encontraron fuentes con las fechas de reapertura de San Antonio Abad, Portales y Nativitas; se toman de los datos.

### 8. Cierres de Zócalo/Tenochtitlan

La estación cierra con frecuencia por concentraciones y manifestaciones en la Plaza de la Constitución. Por ejemplo, en mayo – junio de 2025 se mantuvo cerrada por el plantón de la CNTE (en los datos: 15 may – 7 jun 2025).

- Mediotiempo: [Estaciones del metro cerradas en junio de 2025](https://www.mediotiempo.com/otros-mundos/metro-cdmx-que-estaciones-permaneceran-cerradas-en-junio-2025)

Los demás cierres cortos (8 de marzo, fiestas patrias, 20 de noviembre) no se documentaron uno por uno.

### 9. Retiro del boleto magnético (2023 – 2024)

El retiro fue escalonado: desde el 2 de septiembre de 2023 las líneas 4 y 6 solo aceptan la tarjeta de Movilidad Integrada, y se fueron sumando más líneas. El 19 de abril de 2024 fue el último día con boleto en las líneas 2 y 3. Esto explica los ceros de la base desglosada por tipo de pago (sección 14 del notebook).

- La Crónica: [Eliminan boleto del Metro en Líneas 4 y 6](https://www.cronica.com.mx/metropoli/eliminan-boleto-metro-todas-estaciones-lineas-4-6.html)
- N+: [Último día para comprar boletos del Metro](https://www.nmas.com.mx/ciudad-de-mexico/cuando-dejan-de-vender-ultimos-boletos-del-metro-cdmx-dia-final-para-comprar)

## Discrepancias entre los datos y las fuentes

1. **Línea 9 (2021):** el cierre se anunció hasta el 11 de abril, pero los datos tienen afluencia desde el 7 de abril. Puede que la reapertura se adelantara; no se encontró confirmación.
2. **Línea 12, tramo Tezonco – Tláhuac:** la reapertura oficial fue el 30 de enero de 2024, pero los datos muestran afluencia desde el 10 – 18 de enero, con días intermitentes en cero hasta el 29. Puede haber habido operación parcial o pruebas con pasajeros antes de la inauguración. Para la fase 4, la fecha de intervención de este tramo debe elegirse con cuidado.
3. **Línea 1, Isabel la Católica:** reabrió el 29 de octubre de 2023, pero solo para descenso, así que no registró entradas hasta el 13 de septiembre de 2024. Los datos miden **entradas**: una estación abierta solo para descender aparece como cerrada.
4. **Línea 1, Tacubaya:** los datos registran afluencia desde el 11 de noviembre de 2025, cinco días antes de la reapertura oficial del 16 de noviembre. Pendiente de explicar.
5. **Línea 9, Ciudad Deportiva (2023):** según las fuentes cerró el 17 de diciembre de 2023 junto con Puebla y Pantitlán, pero los datos tienen afluencia en varios días hasta el 29 de diciembre.
6. **Línea 2, Chabacano (2026):** los datos la muestran sin afluencia hasta el 22 de junio, aunque las fuentes reportan la reanudación de la línea el 4 de junio.

## Cierres sin fuente

- **Coyoacán (Línea 3):** 12 may – 17 jun 2021 (37 días).
- **Insurgentes (Línea 1):** cierres intermitentes de septiembre a diciembre de 2021, incluido un periodo continuo del 1 de noviembre al 20 de diciembre.
- **Zócalo/Tenochtitlan:** 13 ago – 28 sep 2021 (47 días).
- Cierres de fin de semana en la Línea B (10 – 11 ene 2026) y en la Línea 12 (12 – 13 sep 2026).

## Fuentes

Todas las fuentes consultadas, por orden alfabético del medio. Las fechas son las de publicación, cuando se conocen.

**Datos**

- Portal de Datos Abiertos de la CDMX. *Afluencia diaria del Metro CDMX* (bases simple y desglosada, versión con datos hasta el 31 de octubre de 2026). https://datos.cdmx.gob.mx/dataset/afluencia-diaria-del-metro-cdmx

**Noticias**

- Chilango. *Línea 9 del Metro ya reabrió hasta Pantitlán* (10 sep 2024). https://www.chilango.com/noticias/transporte/linea-9-del-metro-reabre-hasta-pantitlan/amp/
- Chilango. *Metro de CDMX cierra estación Auditorio hasta nuevo aviso; así operará la Línea 7* (dic 2025). https://www.chilango.com/noticias/transporte/metro-auditorio-de-cdmx-cierra-hasta-nuevo-aviso-asi-operara-la-linea-7/amp/
- Chilango. *Línea 1 del Metro abre hasta Observatorio: así quedaron las estaciones y tiempos de recorrido* (16 nov 2025). https://www.chilango.com/noticias/linea-1-del-metro-abre-hasta-observatorio-asi-lucen-estaciones-tiempos-recorrido/
- Chilango. *Anuncian remodelación de la Línea 2 del Metro CDMX en 2026: estaciones cerradas, horarios y fecha de inicio* (feb 2026). https://www.chilango.com/noticias/linea-2-metro-cdmx-remodelacion-2026-estaciones-cerradas-horarios-fecha/
- Excélsior. *Anuncian cierre de Metro Nativitas y Portales CDMX hasta nuevo aviso* (abr 2026). https://www.excelsior.com.mx/ciudad-de-mexico/anuncian-cierre-metro-nativitas-y-portales-cdmx-hasta-nuevo-aviso
- Expansión Política. *A un año del incendio del 'cerebro' del Metro, las líneas 1, 2 y 3 operan al 60%* (9 ene 2022). https://politica.expansion.mx/cdmx/2022/01/09/voces-un-ano-incendio-cerebro-metro-lineas-1-2-y-3-al-60
- Expansión Política. *Reabren tramo de la Línea 1 del Metro de la CDMX* (29 oct 2023). https://politica.expansion.mx/cdmx/2023/10/29/reabren-tramo-de-la-linea-1-del-metro-de-la-cdmx
- Expansión Política. *Reapertura de la Línea 9 del Metro: ya están funcionando todas las estaciones* (10 sep 2024). https://politica.expansion.mx/cdmx/2024/09/10/reapertura-linea-9-del-metro
- Infobae. *Metro CDMX: la Línea 1 restablecerá el servicio este lunes 25 de enero* (24 ene 2021). https://www.infobae.com/america/mexico/2021/01/24/metro-cdmx-la-linea-1-restablecera-el-servicio-este-lunes-25-de-enero/
- Infobae. *Línea 1 del Metro CDMX abre tramo Cuauhtémoc–Chapultepec* (23 abr 2025). https://www.infobae.com/mexico/2025/04/23/linea-1-del-metro-cdmx-abre-tramo-cuauhtemoc-chapultepec-a-partir-de-esta-hora-dara-servicio/
- La Crónica de Hoy. *Eliminan boleto del Metro en Líneas 4 y 6* (sep 2023). https://www.cronica.com.mx/metropoli/eliminan-boleto-metro-todas-estaciones-lineas-4-6.html
- La Crónica de Hoy. *Línea 12 del Metro abre en su totalidad a 3 años del colapso* (30 ene 2024). https://www.cronica.com.mx/metropoli/linea-12-metro-abre-totalidad-3-anos-colapso.html
- La Crónica de Hoy. *L2 del Metro opera con cierres parciales y servicio dividido hasta junio por obras en Calzada de Tlalpan* (29 may 2026). https://www.cronica.com.mx/metropoli/2026/05/29/l2-del-metro-opera-con-cierres-parciales-y-servicio-dividido-hasta-junio-por-obras-en-calzada-de-tlalpan/
- La Jornada. *Obras de movilidad y Línea 2 a 24 días del Mundial* (18 may 2026). https://www.jornada.com.mx/2026/05/18/capital/037n3cap
- La Razón. *Metro CDMX: CD Deportiva, Puebla y Pantitlán, cerradas del 27 de marzo al 11 de abril* (mar 2021). https://www.razon.com.mx/ciudad/metro-cdmx-27-marzo-11-abril-cerradas-cd-deportiva-puebla-pantitlan-l9-427507
- Mediotiempo. *¿Hasta cuándo? Estas estaciones del metro estarán cerradas en junio* (jun 2025). https://www.mediotiempo.com/otros-mundos/metro-cdmx-que-estaciones-permaneceran-cerradas-en-junio-2025
- Milenio. *Reabren la estación Auditorio de la Línea 7 tras permanecer cerrada por 5 meses* (18 may 2026). https://amp.milenio.com/comunidad/reabren-la-estacion-auditorio-de-la-linea-7
- N+. *Reabren tramo elevado de Línea 12 del Metro tras casi 3 años cerrado* (30 ene 2024). https://www.nmas.com.mx/ciudad-de-mexico/linea-12-metro-reapertura-tramo-elevado-empieza-funcionar-hoy-30-de-enero-2024/
- N+. *¡Adiós, vaquero! Último día para comprar boletos del Metro CDMX* (abr 2024). https://www.nmas.com.mx/ciudad-de-mexico/cuando-dejan-de-vender-ultimos-boletos-del-metro-cdmx-dia-final-para-comprar
- N+. *Reabre tramo en Línea 1 del Metro CDMX después de 1 año en remodelación* (13 sep 2024). https://www.nmas.com.mx/ciudad-de-mexico/reabren-linea-1-metro-cdmx-estaciones-balderas-salto-del-agua-ya-funcionan-remodelacion/
- N+. *Metro CDMX: ¿ya hay servicio en todas las estaciones de la Línea 1?* (17 nov 2025). https://www.nmas.com.mx/ciudad-de-mexico/sociedad/ya-abrieron-todas-estaciones-linea-1-metro-cdmx-hoy-17-de-noviembre-2025-servicio-en-rosa/
- SDP Noticias. *¿A qué hora abre la Línea 12 del Metro CDMX? Reapertura de un tramo* (15 ene 2023). https://www.sdpnoticias.com/estados/cdmx/a-que-hora-abre-la-linea-12-del-metro-cdmx-sigue-la-reapertura-de-un-tramo-en-vivo-hoy-15-de-enero/
- UnoTV. *¡Que no te sorprenda! Cerrarán estas estaciones de Línea 9 del Metro en estas fechas* (mar 2021). https://www.unotv.com/estados/ciudad-de-mexico/metro-cdmx-del-27-de-marzo-al-11-de-abril-cierre-en-estas-estaciones-de-la-linea-9/

*Consultadas el 19 de diciembre de 2026.*