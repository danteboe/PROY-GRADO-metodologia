# ¿Quién participa en la movilidad internacional?

Juan David Torres Albarracín · Universidad de los Andes · 2026

Este repositorio documenta cómo se identifican las experiencias de internacionalización en los historiales de cursos y cómo se comparan las trayectorias académicas de quienes participan y quienes no. **Los datos institucionales no se distribuyen.** Los cuadernos se entregan sin salidas, imágenes incrustadas ni metadatos de ejecución.

## Anexos metodológicos

| Anexo | Pregunta que responde |
|---|---|
| [01 · Inventario](notebooks/01_inventario_fuentes.ipynb) | ¿Qué representa cada fila y qué claves permiten relacionar las fuentes? |
| [02 · Calidad](notebooks/02_calidad_datos.ipynb) | ¿Cómo se corrigen caracteres y se revisan faltantes y duplicados? |
| [03 · Preparación](notebooks/03_preparacion_dataset.ipynb) | ¿Qué cursos cuentan como experiencias y cómo se agrupan por estudiante? |
| [04 · Exploración](notebooks/04_eda_univariado_bivariado.ipynb) | ¿Cómo se distribuyen los atributos académicos y demográficos? |
| [05 · Participación](notebooks/05_eda_internacionalizacion.ipynb) | ¿Cómo varían los indicadores por año, modalidad y programa? |
| [06 · Comparación](notebooks/06_comparativo_inferencial.ipynb) | ¿Qué magnitud tienen las diferencias y las asociaciones ajustadas? |
| [07 · Evolución](notebooks/07_historico_evolucion.ipynb) | ¿Cómo se diferencian la composición anual y la tasa de inicio? |

Al final de cada cuaderno se conserva una selección fija de resultados agregados del estudio. Los resultados incluyen totales, porcentajes, comparaciones y gráficos de barras reconstruidos a partir de las cifras mostradas. No se regeneran al ejecutar las celdas. La presentación de resultados aporta el avance previo a la primera experiencia del cuaderno 05. Las consultas anuales del Explorador complementan la serie del 07 entre 2024 y 2026. Un estudiante puede tener varios cursos. En el historial de movilidad se identificaron 8.067 personas distintas. De ellas, 8.036 pertenecen a la población analítica y cuentan como participantes en las tasas históricas. La participación acumulada y la tasa anual de primera experiencia tienen denominadores distintos.

## Anexo B · Presentación de resultados

[Consultar la presentación (versión pública)](Anexo_B_presentacion_publica.pdf). Esta selección conserva la numeración de las diapositivas originales y los resultados agregados pertinentes. Se excluyeron datos y desgloses que pudieran facilitar la identificación de grupos con pocos integrantes. La presentación completa y el tablero requieren acceso autorizado.

## Prueba sin acceso a las fuentes

Con Python 3.12, desde la raíz y en un entorno virtual activo, ejecute lo siguiente.

~~~sh
python -m pip install -r requirements.txt
python -m pytest -q
~~~

Las pruebas generan datos ficticios en memoria. [La prueba de movilidad](tests/test_internationalization.py) crea tres cursos por persona, excluye el intercambio nacional y comprueba el año de la primera experiencia internacional. Las otras dos pruebas de módulo verifican la composición y las tasas históricas, incluida la supresión por tamaño de grupo. Estos ejemplos permiten comprobar los métodos sin reconstruir cifras institucionales.

## Ejecución completa en un entorno autorizado

1. Trabaje en una copia local aislada. Coloque las fuentes autorizadas en `data/` con los nombres genéricos de [SOURCES](src/config.py). El inventario usa las doce fuentes. Para trabajar con fuentes ficticias completas, conserve los nombres de columnas y tipos que seleccionan [la preparación](src/build_dataset.py) y [la extracción de cursos](src/internationalization.py). Use la misma clave ficticia en cada fuente, periodos en formato AAAASS y suficientes casos por grupo para superar los umbrales.
2. Inicie `python -m jupyter lab` y ejecute los cuadernos del 01 al 07, de arriba hacia abajo. El 03 crea los archivos locales de eventos y estudiantes en `data_processed/`. También puede generarlos con `python -m src.build_dataset` antes de abrir el 04.
3. Los cuadernos 06 y 07 usan los módulos de comparación, composición y tasas de `src/`. Las figuras y tablas se escriben en `reports/`. Las verificaciones que dependían del tablero privado se excluyeron de esta edición. El código de análisis funciona sin conexión al tablero.

Las salidas de una ejecución local pueden incluir grupos pequeños. No comparta los archivos generados ni guarde cambios sobre los cuadernos públicos con resultados de ejecución. Las reglas de exclusión de Git no eliminan salidas incrustadas en archivos ya versionados. Revise las celdas, los metadatos y los cambios antes de publicar cualquier revisión.

## Cita

En GitHub, abra el cuaderno y pulse **y** para obtener el enlace permanente de esa versión. Cite autor, título del cuaderno, institución, año, enlace y fecha de consulta.
