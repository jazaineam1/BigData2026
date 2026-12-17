# S01 · ¿Publicarías el informe de Compras Claras?

Universidad Central · Maestría en Analítica de Datos · Big Data · Grupo 2  
Plan docente · 159 minutos · Iteración 06 · 17 de diciembre de 2026

**Decisión que debe tomar el estudiante.** Laura recibió 200 filas de contratación. Para publicar un conteo por entidad debe probar que llegaron los procesos esperados, que cada uno aparece una vez y que el cálculo se conserva al trabajar por partes. El informe tiene un límite importante. Sin valores contractuales no permite comparar gasto.

**Dos recursos para el grupo.** Abrir la [presentación](../revision/s01.html#portada) y descargar el [cuaderno](../revision/s01-laboratorio.ipynb) de la misma versión. El apéndice amplía la teoría y las pruebas. En clase detenerse en A8.5. Las guías y los validadores son para el docente.

## Instrumento para el ensayo

El docente abre [S01_piloto_159.html](S01_piloto_159.html) localmente en su navegador. Registra cantidades agregadas y minutos reales sin nombres. Para conservar el trabajo, descarga el JSON antes de cerrar la pestaña. El instrumento funciona sin servidor. No agrega un recurso al recorrido del estudiante.

## 1. Preparar el inicio

El [cuaderno de la rama en Colab](https://colab.research.google.com/github/jazaineam1/BigData2026/blob/mejora-pedagogica-integral/revision/s01-laboratorio.ipynb) se abre directamente. Si se usa el ZIP de una versión anterior, cargar el cuaderno de ese mismo ZIP. Antes de clase, abrir la presentación sin iniciar sesión. Probar en Colab con una cuenta equivalente a la del estudiante y ejecutar la ruta guiada en CPU. Si falla el acceso, usar la actividad de la presentación para contrastar las predicciones y dejar pendiente la evidencia Python. No contar la incidencia como error conceptual. Mantener cerrados los resultados de referencia hasta recoger la primera decisión.

**Primera intervención.** «Es jueves. Laura tiene cuatro páginas de 50 filas y debe informar sobre 200 procesos. ¿Quién publicaría ya? ¿Quién comprobaría algo más? Si hoy solo pudieran pedir una columna para comprobarlo, ¿cuál pedirían?»

Recoger tres elecciones posibles, publicar, solicitar más filas o verificar identificadores. Mostrar A B C y C D E frente a la lista A–F. Dar tiempo para que alguien señale F. Preguntar por qué borrar la segunda C sigue dejando el archivo incompleto. El salto a 200 conserva el mecanismo que acaban de comprobar con seis.

## 2. Conducir la sesión

| Minutos | Acción docente y del grupo | Evidencia para avanzar |
|---|---|---|
| 0–28 | Votar, resolver el ejemplo de seis procesos, localizar el cuello de botella y elegir formato. | El estudiante distingue fila, proceso y entidad. Expresa capacidad en filas por unidad de tiempo. |
| 28–48 | Abrir la copia fija de SECOP, revisar esquema, agrupar con pandas y cambiar el subconjunto. | Reconoce 200 procesos y 51 nombres de entidad. Identifica el denominador de cada conteo. |
| 48–58 | Pausa. | Mantener el entorno abierto. |
| 58–81 | Pedir cuatro páginas de 50 con salto 40. Corregir el desplazamiento, discutir orden y fuente mutable. | 200 filas, 170 IDs, 30 faltantes y 30 repeticiones. Con salto 50 quedan 200 únicos. |
| 81–102 | Sumar conteos parciales y medir memoria lógica al cambiar el bloque. | Mismo conteo por entidad. Señala por qué una medición local no garantiza mayor velocidad. |
| 102–115 | A7. Crear el paquete guiado, abrirlo y alterar una copia. | Señala qué control rechaza la alteración y conserva intacto el original. |
| 115–140 | A8.1–A8.4. Dar 4 min para predecir, 8 para construir, 8 para contrastar y 5 para exportar. | Conservar el intento propio, registrar ayudas y distinguir que el archivo sea válido de que la defensa esté completa. |
| 140–149 | A8.5. Cambiar únicamente el número de procesos y revisar el ZIP de práctica. | El resultado cambia en el borde. Identifica la ausencia y la repetición en una copia de igual longitud. |
| 149–154 | Defender la decisión por parejas. Con número impar usar un trío. | Cada persona muestra una salida, una decisión y su límite. |
| 154–159 | Repetir el voto inicial y entregar el esquema de relevo. | Identifica la fuente, unidad de análisis, cobertura y frecuencia desconocida. |

Si se retrasa el grupo, sustituir la ampliación HTTP por un caso breve. Proteger el descanso, el ensayo autónomo y la defensa. La duración está presupuestada. Hace falta medirla en aula.

### Minutos 110–115 · El falso positivo de los totales

Pide una predicción durante un minuto. Dedica dos minutos a comparar «Intercambiar entidades» e «Invertir orden» en 16B. En un minuto, localiza en A7 los procesos CO1.REQ.10017413 y CO1.REQ.10021334. El último minuto se usa para decidir qué publicar. Ambas alteraciones cambian la serialización. Solo el cruce cambia las asociaciones. Conserva las asignaciones originales y usa exclusivamente copias para el ejercicio.

## 3. Resolver la dificultad en el punto exacto

| Lo que observas | Primera pista | Prueba de recuperación |
|---|---|---|
| «Hay 200 filas, está completo» | Pide el primer y último ID de cada página. | Encuentra el solapamiento y muestra un ID ausente. |
| «Elimino duplicados y listo» | Pregunta dónde reaparece F al eliminar C. | Distingue limpiar de volver a adquirir. |
| Confunde páginas y bloques | Pregunta qué parámetro cambia una solicitud a la fuente. | Mantiene la página fija y cambia solo el bloque. |
| Predice cero en el último grupo exacto | Haz repartir 12 fichas en grupos de 4. | Cuenta las fichas en el tercer grupo. |
| Presenta un ZIP antiguo | Pide comparar el universo declarado y los identificadores. | Verifica el corte vigente y vuelve a abrir el paquete. |
| Deduce gasto a partir de frecuencias | Pide señalar la columna de importe y su unidad. | Elige una conclusión que solo requiera procesos y entidad. |

## 4. Probar transferencia sin revelar la solución

En la actividad 18, dedicar dos minutos a anticipar, tres a contrastar, dos a reabrir el archivo y dos a investigar la copia alterada. En la primera ronda mantener 21 filas por página y 14 por bloque. Después pedir a otra persona elegir un corte distinto sin dar la respuesta. Registrar la predicción antes de pulsar el botón. En Python, escribir los cuatro números en MI_PREDICCION y comprobarlos. El modo None equivale a demostración guiada.

| Procesos | Páginas | Última página | Bloques | Último bloque | Para qué sirve |
|---|---|---|---|---|---|
| 84 | 4 | 21 | 6 | 14 | Ambos grupos terminan llenos. |
| 85 | 5 | 1 | 7 | 1 | Una fila abre dos grupos nuevos. |
| 83 | 4 | 20 | 6 | 13 | Se conserva la cantidad de grupos y cambia su ocupación. |
| 105 | 5 | 21 | 8 | 7 | Solo las páginas terminan llenas. |
| 126 | 6 | 21 | 9 | 14 | Ambos grupos vuelven a terminar llenos a otra escala. |

**Profundización de maestría.** Dos resultados con idénticos identificadores pueden diferir en sus entidades. Si todos los procesos siguen presentes, ¿qué se necesita comparar para sostener que el conteo por entidad se conserva? Solicitar una comparación de los pares ID y entidad antes de aceptar el agregado. Distinguir explícitamente la igualdad de conjuntos, multiplicidades y contenido. Un orden estable tampoco congela una fuente viva mientras se pagina.

## 5. Decidir con evidencia

Usar el [registro de piloto](plan-piloto-s01.md). Medir producto verificado entre quienes iniciaron A7 y variante completa sin pista conceptual entre quienes iniciaron A8. Las metas existentes son 80 % y 70 %. Registrar por separado los fallos de acceso. En la nueva comprobación observar si el estudiante detecta el ZIP desactualizado y el faltante oculto sin ayuda. Esta observación es formativa y conserva la rúbrica oficial.

El 4,34/5 corresponde a la valoración anterior. Para recalificar se necesitan ensayo de 159 minutos, acceso estudiantil, revisión editorial de originalidad y observaciones de autonomía. Se mantienen el umbral 4,5/5 y el mínimo de 4 por dimensión esencial. S02 sigue bloqueada.

## 6. Referentes y decisiones de diseño

- [Harvard CS50P, Tip Calculator](https://cs50.harvard.edu/python/psets/0/tip/). La tarea combina pruebas manuales y un verificador. Aquí el estudiante predice los tamaños, comprueba con registros y puede repetir el intento.
- [DataTalks.Club, Data Engineering Zoomcamp](https://datatalks.club/courses/de-zoomcamp/faq/project). La revisión entre pares exige que otro pueda seguir el trabajo. Aquí se contrastan el archivo y una decisión con una pareja, sin cambiar la nota oficial.
- [Institute of Education Sciences, guía de práctica](https://ies.ed.gov/ncee/WWC/PracticeGuide/1/Published). Se alterna un ejemplo resuelto con problemas independientes. El grupo empieza con seis filas, pasa a 200 y enfrenta un cambio de corte.
- [Databricks, talleres de fundamentos](https://www.databricks.com/resources/webinar/databricks-foundational-workshops). Se adapta el trabajo práctico orientado a una tarea de ingeniería. S01 puede realizarse con datos incorporados sin abrir una cuenta de Databricks.

Son decisiones de diseño. La comparación no demuestra superioridad ni resultados de aprendizaje en esta cohorte.

## Iteración 08 · Proyectar y experimentar

Abrir la presentación y dejar que el grupo interprete el mosaico. Cada marca corresponde a un ID esperado. En la primera actividad, mover el salto de 40 a 50 y luego a 60. Pedir anticipar qué ocurrirá antes de iniciar la simulación. En 12B volver al mismo mapa y comprobar en A5 las ausencias con Python. Las animaciones recorren parámetros y pueden pausarse. No representan tiempos reales de procesamiento.

En las escenas de entidades se trabaja con los primeros registros del corte, no con una muestra aleatoria. En memoria, distinguir el modelo mínimo por tipo de la medición de pandas. En la media, el ejemplo interactivo y el del cuaderno tienen lotes diferentes. Pedir explicar por qué se conserva el método y cambia el resultado. En el cuaderno los seis gráficos guardados son referencias, se actualizan al ejecutar. Requieren matplotlib. El apéndice se despliega por tema. Se conservan 159 minutos y dos recursos.
