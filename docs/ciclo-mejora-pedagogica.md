# Ciclo de mejora pedagógica · Big Data 2026

## Encargo y límites

Trabajar en `mejora-pedagogica-integral`. No fusionar con `main`, no desplegar páginas oficiales, no enviar nada a estudiantes ni compartir archivos o cambios nuevos con terceros sin la aprobación explícita de Antonino tras mostrarle el contenido. Una sesión ofrece dos recursos de estudiante: presentación y cuaderno; matrices y pruebas son de uso docente. No se abre S02 hasta que S01 alcance 4,50/5 en la rúbrica vigente con evidencia real. Los 150 minutos son duración a comprobar, no una deducción del número de palabras.

## Una vuelta por semana, con trabajo entre revisiones si se desbloquea algo

1. **Agente estudiante:** empieza por la portada en una copia limpia, sin libreto docente ni solución. Descarga el cuaderno de esa versión. Ejecuta el núcleo guiado y la transferencia con una combinación propia; fuerza un error y recupera. Reporta pantalla/celda, esperado, observado, severidad y una mejora. Marca “simulado” cuando corresponda: no produce métricas humanas.
2. **Agente profesor:** alinea objetivo observable, práctica y evidencia; decide qué acortar y qué proteger, aplica cambios y documenta mediaciones. Evalúa con los mismos pesos de la [rúbrica original](evaluacion-pedagogica-s01.md), sin autoaprobar un cambio no observado. No lee respuestas o datos personales para una prueba sintética.
3. **Integración:** prioriza bloqueos y errores conceptuales sobre ampliaciones. Regenera la presentación y compara diff. Prueba los dos recursos juntos, recuperación de errores y descargas, en móvil/proyección y con teclado cuando el navegador lo permita. Registra qué falló y qué sigue sin prueba.
4. **Piloto humano:** ejecuta el [plan de 150 minutos](plan-piloto-s01.md) con permisos equivalentes a los de estudiante y mide tiempos, cohortes y bloqueos por separado. Preserva: ≥80 % producto y ≥70 % variante autónoma según criterios del piloto. Reporta tasas con numeradores y denominadores, sin nombres. No extrapoles de agentes simulados.
5. **Decisión:** si el piloto y la misma rúbrica superan el umbral inclusivo de 4,50, continúa con S02 en el próximo ciclo. Si no, corrige S01 según evidencia y vuelve a probar. Tras cada vuelta guarda versiones reproducibles y reporta solo una mejora comprobada, una regresión o un bloqueo que requiera una decisión. Si dos vueltas no aportan evidencia nueva y solo falta el piloto, pausa hasta recibirla; no repitas alertas.

## Referentes de revisión

- [Carnegie Mellon, Eberly Center: alineación de objetivos, prácticas y evaluación](https://www.cmu.edu/teaching/assessment/basics/alignment.html). Comprobar que cada objetivo termina en una evidencia que mide esa habilidad.
- [CAST, pautas de Diseño Universal para el Aprendizaje](https://udlguidelines.cast.org/). Alternativas razonables para interpretar, participar y demostrar aprendizaje, sin cambiar el objetivo.
- [W3C, WCAG 2.2](https://www.w3.org/TR/WCAG22/). Usar teclado, foco visible y reflujo como comprobaciones puntuales; no constituyen certificación de conformidad.

## Iteración 1: registro

La simulación estudiantil reprodujo la ruta de 200 procesos y 51 entidades, con 6 páginas y 8 bloques, y la variante de división exacta N=84, L=21, C=14: 4 páginas de 21 y 6 bloques de 14. Señaló un salto silencioso al cuaderno remoto, un encabezado ambiguo, un diagnóstico que detenía ambos ejercicios al primer error y una defensa engañosamente completada con un punto. La integración prioriza esas cuatro barreras. La matriz y el plan unifican el tiempo de aula. La revisión sigue en 4,34/5 provisional hasta obtener evidencias de estudiantes reales; no se ha iniciado S02.

### Pruebas de integración de esta versión

- Notebook completo sin consulta viva: ejecución Python por celdas, casos de borde y contrato de contraste del plan.
- Regresión del estudiante: 4/4 en división exacta, ambos diagnósticos visibles cuando fallan, avance de una tarea mientras falla la otra, cuatro paquetes íntegros al corregir las dos. Se rechaza texto libre (incluido un punto), booleanos y enteros fuera de rango; el ticket registrado nunca aprueba la defensa.
- Chromium, desde la portada servida por HTTP local: navegación, A8 y descarga del cuaderno con igualdad byte a byte en 360×800, 1366×768 y 1920×1080. Quedan 24 combinaciones diapositiva/tamaño con desplazamiento interno en los paneles de proyección; la navegación por teclado de esos paneles pasó. No se certifica ajuste de proyección.
- Pendientes: prueba con cuenta de estudiante en Colab y piloto humano. No se elevó la nota ni se abrió S02.

## Iteración 2: proyección de S01

- En escritorio se ve primero la ilustración, la tarea y su límite. **Abrir actividad** expande el experimento en la misma diapositiva. **Explorar** deja abiertas las actividades al navegar. En móvil la actividad está abierta de entrada; sus controles siguen disponibles sin entrar a un modo adicional.
- Al expandir, el documento desplaza la actividad completa. Las tablas y el código no tienen un segundo desplazamiento vertical. No se reduce la tipografía para forzar el ajuste. La ruta de aula descarga el cuaderno de esta versión en vez de enviar a un Colab genérico sin mostrar cuál archivo usar.
- El criterio de esta vuelta es comprobable: ajustar la vista inicial de las 26 pantallas a 1280×720, 1366×768 y 1920×1080; abrir y cerrar con teclado; comprobar las actividades expandidas y el ancho a 360×800; ejecutar A8 y descargar el cuaderno exacto. No se afirma que todas las actividades desplegadas quepan en una sola pantalla.
- El siguiente control sigue siendo real: acceso en Colab con permisos equivalentes a estudiante y ensayo humano según el plan de 150 minutos. No se altera el resultado provisional ni se inicia S02.

**Resultado:** Chromium aprobó los 78 recorridos de proyección (26 pantallas × tres tamaños de escritorio) y las 26 pantallas a 360×800. Al abrir las actividades no aparece desplazamiento vertical interno. A8 conserva sus predicciones al cerrar y reabrir, y la descarga del cuaderno desde la ruta de aula coincide byte a byte con el archivo de la versión. La versión anterior tenía 24 combinaciones con desplazamiento interno en los dos tamaños de escritorio medidos entonces. El ensayo del proyector físico y la usabilidad del grupo no se dan por verificados.

## Iteración local 03 · reanudación, descarga y evidencia docente

- Al reejecutar A8.1 se descartan los controles de la configuración anterior. Se reprodujo el fallo con una variante completa de 84 procesos y una nueva de 85 sin reejecutar los pasos intermedios. Antes se mezclaban evidencias; ahora se conserva el ZIP anterior y la nueva salida queda guiada hasta completar A8.2 y A8.3. La recuperación también indica qué paso falta.
- A8.4 incorpora una descarga voluntaria del ZIP verificado y una ruta para Jupyter. Se comprobó el archivo local y se simuló la llamada de descarga de Colab; esto no sustituye una prueba con cuenta institucional.
- El registro docente separa minutos reales, logros y apoyos de cada fase del reto. Mantiene las metas, la rúbrica, la nota provisional de 4,34/5 y el bloqueo de S02. No se añadió un recurso de estudiante.

## Iteración local 04 · escribir el caso A8 y corregir el ticket

- **Recorrido de estudiante simulado.** El deslizador de N ofrecía 159 posiciones y cambiarlo reconstruía el formulario. En la diapositiva 17 se introducen N, límite y bloque como enteros; el caso y las predicciones anteriores se conservan hasta pulsar **Aplicar caso**. **Volver al caso aplicado** conserva también la retroalimentación anterior. Con cambios pendientes no se puede comprobar o exportar el caso equivocado; los valores fuera de rango se explican sin borrar el trabajo.
- **Revisión pedagógica simulada.** En A8.4 cada campo del ticket queda pendiente, coincide o requiere revisión. Una respuesta incorrecta muestra una pista, no la solución. El ZIP conserva el diagnóstico, no otorga nota, y mantiene la defensa pendiente. El curso conserva sus dos recursos y no cambia la rúbrica.

**Evidencia:** las 26 pantallas pasaron en Chromium en cuatro tamaños (360×800, 1280×720, 1366×768 y 1920×1080) sin scroll vertical interno. En cada tamaño se probó escribir 84/21/14 y obtener 4/4, preservar esas predicciones al cancelar el cambio a 85, iniciar un intento vacío al aplicar y verificar que el JSON exportado reflejara 85. También se comprobó el error para N=200, la operación por teclado y la descarga del cuaderno idéntica al archivo de esta versión. El núcleo exacto del cuaderno y tres configuraciones de QA pasaron en Python local, sin consulta viva; se verificaron los estados del ticket en los ZIP y que no certifiquen aprendizaje.

**Puerta:** 4,34/5 provisional. No se verificó un dispositivo Android real, permisos institucionales en Colab, revisión editorial semántica ni ensayo humano de 150 minutos. S02 sigue bloqueada. Nada se publicó.

## Iteración 05 · evidencia vigente, no solo un ZIP visible

- **Estudiante simulado:** después de reejecutar A8.3, «Descarga tu evidencia» podía ofrecer el ZIP anterior con el mismo nombre. Ahora reejecutar cualquier paso de A8 que produce o modifica evidencia deja esa descarga pendiente. A8.4 debe regenerar y verificar la entrega integral. Los archivos anteriores se conservan. Se comprueba que el ZIP exterior sea íntegro y que contenga exactamente los paquetes esperados y que sus ZIP internos también se puedan abrir y verificar.
- **Contrato del plan:** `true` y `1.0` ya no pasan como enteros en páginas/filas/bloques. Los JSON auténticos se siguen contrastando con N/L/C, identidades y conteos. El cuaderno explica cómo subir el archivo opcional, copiar su ruta y volver al modo sin archivo.
- **Profesor simulado:** la guía distingue verificar el ZIP en el entorno, descargarlo al dispositivo y demostrar aprendizaje. Si se verifica el producto pero se bloquea la descarga, el registro conserva el logro de A8.4 y anota el bloqueo técnico aparte. Los tiempos, los denominadores y la rúbrica no cambian.

La regresión reproduce el problema de descarga sobre la iteración 04 y prueba reejecución de A8.1/A8.2/A8.3, ZIP parcial, ticket inválido y una entrega con un ZIP interno dañado aun con CRC exterior correcto. También prueba ruta ausente, casos compatibles/no coincidentes, tipos errados de JSON y vuelta a «sin archivo». El ensayo institucional sigue pendiente; ni las pruebas locales ni la aparición del archivo en el entorno acreditan recepción por el navegador, defensa o aprendizaje. S01 sigue en 4,34/5 provisional y S02 permanece cerrada.


## Iteración 06 · S01 en 159 minutos

Se incorpora la iteración 05. Se enlazan la votación de apertura, el control de cobertura y A8.5. Se corrigieron la portada en proyección y el área de activación de los enlaces. La duración consta en el [plan](S01_plan_159min.md).

Se ejecutaron las 35 celdas de código en Python directo. Se verificaron el ZIP, la integridad, la vigencia y las variantes 83, 84, 85, 105 y 126. El navegador Chromium recorrió 26 pantallas en cuatro tamaños, comprobaciones, descargas y cambios de caso. El entorno bloqueó el arranque de un núcleo Jupyter separado. No se probó Colab con cuenta de estudiante. La duración y el aprendizaje aún deben observarse.

## Iteración 07 · Qué puede ocultar un total correcto

**Problema observado.** La apertura de Colab obligaba a subir un archivo a mano. En A8, el apéndice aún pedía una pregunta abierta y una ficha adicional, incompatibles con los cuatro números de la bitácora. En A7 se podía comparar el orden y cambiar un campo, pero faltaba un caso de contenido incorrecto con idénticas distribuciones.

**Intervención.** Se añadió acceso directo a la rama en Colab con descarga de respaldo. En 16B y A7 se intercambian dos entidades en una copia de tres procesos. Se conservan frecuencias de ID y totales por entidad. Dos pares son incorrectos. El caso de orden invertido separa esa discrepancia del cambio de serialización. Se aclaró la diferencia entre conexión para Colab y lectura del corpus incorporado. El apéndice vuelve a usar la bitácora de A8.4. El plan incluye un registro docente local con exportación agregada, sin nombres.

**Revisión editorial.** Entre 386 bloques de 40 palabras o más se comparó el vocabulario mediante similitud coseno de TF-IDF de palabras y pares de palabras, con frecuencia sublineal y frecuencia documental máxima de 0,4. Se revisaron los pares más cercanos. En 12C la ampliación repetía el ejemplo de inserción. Se sustituyó por una eliminación que causa pérdida sin duplicados. En 05B se mantiene la relación con el ejercicio pandas para contrastar la predicción manual con el código. La similitud máxima final fue aproximadamente 0,32. Este análisis interno y las 43.915 palabras tras depuración léxica no prueban originalidad semántica ni autoría.

**Pruebas locales.** El cuaderno se ejecutó en Python directo y en un núcleo IPython en proceso con 35 celdas de código. Chromium verificó 26 pantallas en cuatro tamaños, las cuatro variaciones de 16B y A8. La prueba del registro utilizó datos ficticios, revisó casos sin participantes, denominadores, tiempos y JSON. La apertura pública en Colab se comprobó antes de la actualización. Faltan ejecución con permisos estudiantiles, revisión editorial integral y ensayo real. La valoración anterior sigue provisional.

Comandos desde la raíz del repositorio con Python 3.11 o superior, dependencias del curso, ipykernel, nbformat, nbclient y Playwright con Chromium disponible. Si hace falta, indicar la ruta de Chromium mediante S01_CHROMIUM.

```bash
node utils/build_s01_revision.js --check
node utils/audit_s01_words.js
python utils/validar_s01_revision.py --execute --direct
python utils/probar_s01_kernel.py
python utils/probar_s01_iteracion.py
python utils/validar_s01_revision.py --browser
python utils/probar_piloto_s01.py
```
