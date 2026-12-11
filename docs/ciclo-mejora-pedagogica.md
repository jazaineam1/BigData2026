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
