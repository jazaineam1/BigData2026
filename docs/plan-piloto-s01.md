# S01 · Corrección y plan de validación docente

**Antecedente:** [rama alternativa, commit fb3928f](https://github.com/jazaineam1/BigData2026/commit/fb3928fab9d656a0b13a66f065707c93c1b821c6). Los dos recursos de estudiante están en `revision/`. Este plan es para el docente. Los resultados técnicos vigentes se distinguen de los antecedentes; ver [registro de aceptación](aceptacion-s01-revision.md). No habilita S02 ni autoriza desplegar el sitio oficial.

Ver [plan de intervención de 159 minutos](S01_plan_159min.md).

## 1. Qué quedó implementado

| Parte | Antes | Ahora |
|---|---|---|
| Diapositiva 17, A8 | La tabla aparecía antes de que el estudiante predijera. | Cuatro campos de predicción, diagnóstico por error, modo demostración sin aciertos y exportación después de observar o comprobar. Editar un campo no borra lo escrito. **Aplicar caso** inicia otro intento; **Volver al caso aplicado** conserva las predicciones. |
| A8.1 del cuaderno | Se mostraban diferencias, sin una pista específica para cada error. | La salida muestra qué se predijo, qué ocurrió y qué regla revisar en A4 o A5. |
| A8.3, enlace entre recursos | Un plan internamente válido se marcaba compatible aunque la ejecución del cuaderno tuviera otros parámetros. | Se cotejan N (procesos), L (filas por página) y C (registros por bloque) con el caso que realmente se ejecutó. El cuaderno muestra los valores de ambos y cómo corregirlos. |
| A8.4, evidencia | El ZIP no dejaba explícito el resultado de ese contraste. | `validacion.json` conserva el estado del plan y si hace falta corregirlo, por separado de la integridad de los datos y de la defensa docente. |
| Apertura de la copia | El enlace de la presentación abría el cuaderno anterior. | La presentación del ZIP descarga la copia corregida; se puede subir a Colab o abrir en Jupyter. |

### Reproducción del fallo y recuperación

1. Abre `revision/s01.html` desde la portada alternativa. En la diapositiva 17 prueba **137 procesos, límite 29, bloque 17**. El resultado base es **5 páginas, última de 21; 9 bloques, último de 1**.
2. Exporta `s01-plan.json`. En la ruta autónoma del cuaderno completa los dos ejercicios y ejecuta A8.1 con **138 procesos**, dejando 29 y 17. El nuevo resultado es **5 páginas, última de 22; 9 bloques, último de 2**.
3. Indica el JSON de 137 en `PLAN_PRESENTACION` (A8.3). Ahora aparece **PLAN_NO_COINCIDE** y la tabla muestra **plan: 137 / cuaderno: 138**. A8.4 conserva los paquetes y marca que la comparación debe corregirse.
4. Reexporta el plan para 138 o vuelve a ejecutar el cuaderno con 137. Al igualar los tres valores obtienes **PLAN_COMPATIBLE**. No edites el JSON manualmente.
5. Si el archivo falta o no es JSON válido, el cuaderno explica cómo recuperarlo. Si no se aporta plan, la ruta guiada sigue siendo utilizable. Un plan válido sin ejecución autónoma no se presenta como compatible con una ejecución.

Para registrar este ensayo, descarga el [instrumento local docente](S01_piloto_159.html) y ábrelo en un navegador. Un espacio vacío significa que faltó medir. El valor cero exige haberlo comprobado.

## 2. Plan de aula: 159 minutos

Los tiempos son metas del ensayo, no mediciones. El docente usa solo presentación y cuaderno. El apéndice queda fuera del recorrido obligatorio.

| Tiempo | Qué hace el estudiante | Evidencia y criterio de avance |
|---|---|---|
| 0–28 | Caso de Laura, escala, formatos e identidad. | Identifica el grano y una decisión que sí permiten los datos. |
| 28–48 | Examina el corpus y el cambio de denominador al filtrar. | Diferencia 200 procesos de un subconjunto y de sus grupos por entidad. |
| 48–58 | Pausa. | No se usa para extender exposición. |
| 58–81 | Predice páginas y reconcilia IDs. | Identifica la pérdida o el duplicado aunque el total bruto coincida. |
| 81–102 | Reduce por bloques y compara dos estrategias sobre el mismo conjunto. | Comprueba equivalencia y explica los límites de una medición local. |
| 102–115 | Genera el paquete guiado. Daña una copia y contrasta los resultados. | ZIP legible y explicación del fallo sin dañar el original. |
| 115–140 | A8: 4 min de hipótesis, 8 de construcción, 8 de contraste y 5 de entrega. | Demuestra qué cambia al variar límite, bloque o universo; registra los dos controles de construcción por separado. |
| 140–149 | A8.5. Cambiar el corte y reabrir el ZIP de práctica. | Detecta la sustitución de una fila aun cuando coincide el total. |
| 149–159 | Defensa, bitácora y relevo. | Cita una evidencia del ZIP y distingue cobertura del corpus de representatividad nacional. |

**Si hay retraso:** sustituye la demostración HTTP extendida o el escalamiento por un ejemplo breve. No retires los 25 minutos de práctica autónoma ni los 10 de cierre; si no alcanzan en el piloto, reduce exposición antes de repetirlo. Consulta la [matriz de aprendizaje](matriz-s01-aprendizaje.md).

## 3. Pruebas y paso a S02

- **Python 3.12.16 / pandas 2.2.3:** ejecuté las 33 celdas en orden con siete rutas: guiada sin plan, autónoma válida, predicción errada, plan de otro universo, JSON inválido, plan en modo guiado y archivo ausente. El ZIP guiado incluye un paquete; cada ruta autónoma de prueba conserva cuatro. Verifiqué también las discrepancias de límite y de bloque. Las seis alteraciones del paquete fueron rechazadas en cada ruta.
- **Presentación:** recorrí las 26 pantallas, incluida la pausa, en una simulación DOM con el JavaScript real. Probé la predicción incompleta, incorrecta y correcta, el reinicio al cambiar un control, la demostración y la exportación. Importé en Python el JSON producido por la presentación. También verifiqué en Chromium la navegación desde la portada, las predicciones y la descarga del JSON en 360×800, 1366×768 y 1920×1080. La revisión inicial tenía 24 combinaciones con desplazamiento vertical interno. La [iteración 04](https://github.com/jazaineam1/BigData2026/commit/c0695b620c0e49598578807e0201ecfafa01e2c6) pasó 104 vistas (26 pantallas × cuatro tamaños) sin ese desplazamiento. La prueba de navegador no equivale a una prueba en Android ni en proyector físico. El panel se puede enfocar con el teclado y el modo Explorar muestra la actividad completa. No se comprobó el acceso a Colab con cuenta de estudiante.
- **Prueba corta de acceso antes del piloto:** usar la presentación renderizada y descargar el cuaderno de esa misma versión. Con una cuenta equivalente a estudiante, subirlo desde **Archivo → Subir cuaderno** a un entorno CPU nuevo, sin archivos del docente. Ejecutar la ruta guiada sin el JSON opcional: 200 procesos, 51 entidades, seis páginas, ocho bloques. Ejecutar la exportación integral de A8.4 y luego la celda **Descarga tu evidencia** con `DESCARGAR = True`. Abrir en el dispositivo el ZIP que acaba de llegar, no un archivo anterior con el mismo nombre; comprobar `datos/caso_1.zip` y `validacion.json` (`guiado`, un paquete, defensa pendiente, aprendizaje no certificado). Registrar por separado si fallan el enlace, la cuenta, la ejecución o la descarga. Si el ZIP pareado permite subir el cuaderno a mano, el fallo del enlace sigue registrado. La prueba corta no sustituye el ensayo de 159 minutos.
- **Ensayo pedagógico:** registrar minutos reales de cada tramo, producto verificable / quienes iniciaron A7, desglosado por nivel de ayuda. Autonomía = variante completa H0 / quienes iniciaron A8. En el cierre, observar si la defensa cita una salida propia y señala un límite. Metas de la auditoría previa: al menos 80 % completa el producto y al menos 70 % completa la variante autónoma. Registrar aparte bloqueos de acceso y errores conceptuales.
- **Decisión:** la última evaluación pedagógica documentada sigue en **4,34/5 provisional**. El defecto técnico se corrigió, pero la autonomía y el tiempo todavía no se han observado. Reaplicar la misma rúbrica con el ensayo, sin cambiar sus pesos. S02 solo se abre si S01 obtiene **4,50/5 o más**.

**Entrada local:** desde el repositorio ejecuta `python -m http.server 8000` y abre `http://localhost:8000/revision/`. El cuaderno de la rama alternativa es `revision/s01-laboratorio.ipynb`.

## Registro del piloto (a diligenciar, no resultados)

Usa minutos transcurridos desde el inicio. Registra H0 = sin pista conceptual, H1 = pista, H2 = procedimiento mostrado. El apoyo técnico no cambia por sí solo el nivel conceptual.

| Tramo y criterio observable | Ventana meta | Inicio real | Fin real | Iniciaron | Lograron | H0 / H1 / H2 entre quienes lograron | Bloqueos de acceso | Error conceptual / ajuste |
|---|---|---|---|---|---|---|---|---|
| A7 · ZIP guiado verificado | 102–115 | | | | | | | |
| A8.1 · Cuatro hipótesis antes de revelar resultados | 115–119 | | | | | | | |
| A8.2 · Reducción y paginación verificadas por separado | 119–127 | | | | | | | |
| A8.3 · Cuatro configuraciones; separa cambios de límites y universo | 127–135 | | | | | | | |
| A8.4 · ZIP propio generado y verificado; descarga registrada aparte | 135–140 | | | | | | | |
| A8.5 · Corte nuevo y sustitución detectada | 140–149 | | | | | | | |
| Defensa · Cita una salida propia y señala qué no demuestra | 149–159 | | | | | | | |

Si el ZIP propio se generó y verificó en el entorno, registra el logro de A8.4 aunque falle la descarga. Registra el bloqueo en su columna y deja sin aprobar esa parte de la prueba técnica. Si el acceso impide generar o verificar el ZIP, marca el criterio como **no observable por acceso**, no como error conceptual. Una demostración del docente no acredita ejecución propia. Registra también los bloqueos previos al inicio; no los mezcles con los denominadores de quienes iniciaron A7 o A8.

**Resumen A8:** iniciaron ___; completaron las cuatro fases en H0 ___; bloqueos de acceso que impidieron completarlo ___. No sumes H0 de distintas fases: cuenta solo a quienes completaron todas en H0. Si el denominador es cero, registra «no aplica». Conserva agregados sin nombres ni notas. Si la evaluación queda debajo de 4,50, ajusta y repite S01 sin iniciar S02.

## Comandos de verificación

```bash
node utils/build_s01_revision.js --check
python utils/validar_s01_revision.py --execute --direct
python utils/validar_s01_revision.py --browser-interaction
# Control más estricto: no debe requerir desplazamiento interno en proyección.
python utils/validar_s01_revision.py --browser
```

### Durante la proyección

En pantalla grande, expón primero la tarea y la ilustración. Abre **Abrir actividad** cuando el grupo haya hecho su predicción; el panel se despliega en la misma página. En una secuencia de prácticas, **Explorar** mantiene las actividades abiertas al cambiar de diapositiva. En móvil, la actividad se abre al entrar. Para volver al silencio de la predicción, cierra la actividad sin cambiar de diapositiva: el intento se conserva.
