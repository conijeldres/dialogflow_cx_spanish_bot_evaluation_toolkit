# 11. Análisis de fronteras entre intents de documentación

[English version](11_documentation_intent_boundary_analysis.md) | [Índice de experimentos](README.es.md) | [Inicio del proyecto](../../README.es.md)

- **Fecha:** 22 de diciembre de 2026
- **Estado:** diagnóstico de solo lectura completado; sin entrenamiento ni promoción de una versión candidata.
- **Cohorte de referencia:** V1, V4, V5 y V6 (las cuatro versiones de referencia del [experimento 06](06_cross_version_variability.es.md)).

## Objetivo

Investigar tres errores persistentes del benchmark de desarrollo relacionados con `Documentos requeridos`: TU022, TU024 y TU025. El diagnóstico distingue la competencia entre intents generales y específicos, el solapamiento entre dominios de atención, las referencias implícitas, la variación léxica chilena y el ámbito conversacional. Continúa la [auditoría global de duplicados](10_duplicate_training_phrase_audit.es.md), en lugar de añadir inmediatamente más frases de entrenamiento.

## 1. Auditoría estructural de solo lectura

La auditoría local del 22 de diciembre inspeccionó 11 de 11 intents seleccionados, 171 frases de entrenamiento y 102 segmentos anotados. El JSON de configuración devuelto para V1 y el borrador era idéntico y no cambió durante esta auditoría. Esto comprueba la configuración, no la equivalencia de los modelos entrenados. Entre los intents seleccionados se encontraron dos grupos de duplicados exactos identificados anteriormente: «Quiero saber qué documentos piden» (dos intents) y «Necesito entregar un certificado» (tres intents).

| Intent | Frases de entrenamiento | Comportamiento observado de las rutas |
|---|---:|---|
| Documentación | 25 | Ruta de flujo que abre `Opciones de documentación`, con un menú de temas documentales. |
| Documentos requeridos | 17 | Respuesta directa mediante ruta de flujo; sin página de destino. |
| Entrega de documentos | 10 | Respuesta directa mediante ruta de flujo sobre canales de entrega; sin página de destino. |

Los intents documental general y específico comparten ámbito de flujo en V1. Ninguna de sus rutas directas inspeccionadas tiene condición ni webhook configurado. Los mensajes estáticos describen una demostración, no requisitos reales del establecimiento. La inspección de rutas directas no constituye una evaluación exhaustiva de alcanzabilidad ni de fulfillment. En particular, `Procedimiento entrevista` dispone de cinco rutas de página, pero el intent esperado para los tres textos del benchmark estudiados es `Documentos requeridos`.

Algunas anotaciones de entidades parecen lingüísticamente inadecuadas (p. ej., «sé» como ciudad, «no» como número); su efecto causal no se aisló. No se modifican en este diagnóstico.

## 2. Diseño de pruebas controladas

Un intento objetivo por condición y versión congelada, con nueva sesión por condición/versión; las pruebas contextualizadas reutilizan la sesión tras validar el turno de preparación. El script local pasa la versión de flujo seleccionada al runner parametrizado, con los webhooks deshabilitados. El texto de preparación es «Quiero consultar sobre documentos»; preparación requerida: `Documentación` en `Opciones de documentación`. Se omite el turno objetivo si falla la preparación.

- 25 condiciones × 4 versiones = 100 pruebas objetivo ejecutadas (22 condiciones desde Start Page y tres contextualizadas).
- 12/12 turnos de preparación correctos, con confianza reportada de 1,0.
- 35 registros `OK`, 49 `FAIL` y 16 `OBSERVE`. La última categoría abarca duplicados, conflictos entre intent propietario y objetivo semántico, y pruebas inespecíficas. La preferencia semántica es una hipótesis de diseño, no un consenso independiente de anotación.
- Total de turnos completados representados: 100 objetivo + 12 preparación = 112. No equivale a una factura ni al uso total de la cuenta.

El conjunto incluye deliberadamente frases de entrenamiento exactas y casos seleccionados de desarrollo. Estos recuentos de estados **no** constituyen una nueva exactitud del benchmark ni una estimación sobre holdout. El CSV fuente contiene una fila por combinación única de ID de prueba y versión; se ejecutaron todos los objetivos.

## 3. Frontera entre intent general y específico

| Prueba | Texto en español | Intent propietario | Predicción en V1/V4/V5/V6 |
|---|---|---|---|
| D01 | Quiero consultar sobre documentos | Documentación | Documentación, 4/4 |
| D02 | Quiero saber qué documentos piden | Ambos intents documentales | Documentos requeridos, 4/4 |
| D03 | ¿Qué papeles tengo que llevar? | Documentación | Documentación, 4/4 |
| D04 | ¿Qué papeles debo llevar? | Documentos requeridos | Documentos requeridos, 4/4 |
| D05 | Necesito saber qué documentos debo presentar | Documentación | Documentación, 4/4 |
| D06 | ¿Qué documentos debo presentar? | Documentos requeridos | Documentos requeridos, 4/4 |

Las seis condiciones reportaron confianza 1,0 en las cuatro versiones. D02, D03 y D05 son de observación, no errores puntuados. Consultas prácticamente equivalentes sobre documentos requeridos reciben etiquetas distintas de acuerdo con su intent propietario de entrenamiento, generando distintas rutas: el intent general abre un menú y el específico responde directamente. Esto respalda una hipótesis de refinamiento de fronteras, no demuestra que el duplicado o una frase particular causen un error del benchmark.

## 4. Análisis lingüístico contrastivo

Los recuentos siguientes miden las coincidencias con el objetivo semántico establecido, `Documentos requeridos`, entre las cuatro versiones de referencia. Todos los textos originales en español se mantienen sin traducir ni alterar en ambas versiones.

### TU022 — objetivo comunicativo frente al tema de derivación

| Prueba | Texto | Coincidencias objetivo | Otras predicciones |
|---|---|---:|---|
| D10 | ¿Qué papeles piden? | 4/4 | — |
| TU022 | ¿Qué papeles piden para hacer la derivación? | 0/4 | Solicitar derivación (V1/V6); Seguimiento derivación (V4/V5) |
| D11 | ¿Qué papeles piden para la derivación? | 0/4 | Misma distribución |
| D12 | ¿Qué documentos piden para hacer la derivación? | 0/4 | Misma distribución |

El tema de derivación coincide con un cambio sistemático de las predicciones, incluso al sustituir *papeles* por *documentos*. El patrón es compatible con competencia entre tema e intención; no revela el mecanismo interno de decisión.

### TU024 — referencia implícita y contexto de entrevista

| Prueba | Texto | Coincidencias objetivo | Otras predicciones |
|---|---|---:|---|
| D13 | ¿Hay que llevar algo? | No puntuado | NO_MATCH (4/4) |
| TU024 | ¿Hay que llevar algo para la entrevista? | 0/4 | NO_MATCH (4/4) |
| D14 | ¿Hay que llevar algún documento para la entrevista? | 0/4 | Horario de entrevistas (V1/V4); Documentación (V5/V6) |
| D15 | ¿Hay que llevar algún documento? | 0/4 | Documentación (4/4) |

Explicitar el referente documental modifica la predicción, pero no recupera el objetivo semántico. En D15, el intent general obtiene confianza de 0,956–0,988 (redondeada a tres decimales), lo que ilustra que una confianza alta no garantiza corrección semántica.

### TU025 — variación léxica chilena

| Prueba | Texto | Coincidencias objetivo |
|---|---|---:|
| TU025 | No cacho qué documentos tengo que presentar | 0/4 |
| D17 | No sé qué documentos tengo que presentar | 0/4 |
| D18 | ¿Qué documentos tengo que presentar? | 0/4 |
| D16 | no sé qué documentos solicitan | 4/4 (frase de entrenamiento exacta) |
| D19 | no cacho qué documentos solicitan | 3/4 |

Las primeras tres condiciones seleccionan `Documentación`; D19 selecciona ese intent general solo en V6. Sustituir o eliminar únicamente *no cacho* no corrige el caso original, mientras que la variante coloquial de la frase de entrenamiento exacta se reconoce en tres versiones. La evidencia no permite atribuir el error exclusivamente a la variación léxica chilena.

## 5. Contexto conversacional

| Caso del benchmark | Desde Start Page | Tras validar menú de documentación | Concordancia de predicción |
|---|---:|---:|---:|
| TU022 | 0/4 | 0/4 | 4/4 |
| TU024 | 0/4 | 0/4 | 4/4 |
| TU025 | 0/4 | 0/4 | 4/4 |
| **Total** | **0/12** | **0/12** | **12/12** |

Los tres casos originales reproducen las etiquetas históricas de referencia en las cuatro versiones, y ninguno cambia de intent seleccionado tras la preparación probada (algunos valores de confianza difieren). A diferencia de los casos de entrevista con ámbito de página del [experimento 05](05_contextualized_evaluation.es.md), el contexto de documentación probado no resuelve estos errores. Esto no descarta otros contextos o diseños de rutas.

## 6. Decisión y continuación propuesta

La evidencia controlada motiva probar un intent general más acotado en lugar de añadir otro conjunto de paráfrasis. Intervención propuesta: eliminar exclusivamente estas tres frases existentes de `Documentación`:

- «¿Qué papeles tengo que llevar?»
- «Necesito saber qué documentos debo presentar»
- «¿Debo llevar algún documento?»

Las dos primeras son D03/D05; la tercera es una frase de entrenamiento existente similar a D15, no D15 en sí. Conservar por ahora el duplicado exacto D02, ya que las cuatro versiones de referencia seleccionaron el intent específico. Su tratamiento constituiría una intervención separada.

Antes de aplicar la propuesta: volver a comprobar la igualdad entre referencia y borrador, conservar un checkpoint y validar en dry run la presencia exacta de las frases. Si se aplica, preservar todas las demás frases, rutas, entidades, anotaciones y ajustes NLU; verificar el delta estructural y, posteriormente, evaluar versiones candidatas independientes frente a las cuatro referencias con el benchmark contextualizado de desarrollo de 52 casos, sin modificarlo. Comparar recuentos de versiones correctas por caso objetivo, conservación de casos siempre correctos y regresiones globales. Mantener las versiones originales de referencia. No se afirma ninguna mejora ni se promueve candidata alguna en el experimento 11.

## Evidencia y reproducibilidad

- [CSV público de pruebas controladas (100 filas)](../../results/public/documentation_controlled_probes_2026-12-22.csv), exportación sin pérdida de campos ni filas del archivo local compartido `documentation_controlled_probes_run1_2026-12-22.csv` tras revisar campos y contenidos (UTF-8 sin BOM y saltos LF). SHA-256 del original: `de3e2b62c66fd218dd76ccc973a2b577bccd7097c7df425cd243bdda2705af35`. SHA-256 de la proyección pública normalizada LF: `ec45bc0a8ada861743823545b276e2ea05ffbfbdc86dd795aa1666a2cc220769`.
- Auditoría local: `documentation_intents_diagnostic_2026-12-22.txt` (SHA-256: `64d66f9ccd00f24c70b7f520e185d319bc029511c5ff94107832856f70b708b5`); los hallazgos estructurales anteriores proceden de ese log compartido. La auditoría completa y la configuración de recursos quedan fuera de la selección pública.
- Scripts locales: `src/diagnose_documentation_intents.py`, `src/probe_documentation_intents.py`; runner compartido: [nlu_runner_version_param.py](../../src/nlu_runner_version_param.py). Los dos primeros requieren revisión independiente antes de publicarse; no se ejecutó nuevamente el agente para redactar este informe.

El primer intento de ejecutar las pruebas fue bloqueado por un error de facturación deshabilitada en la API; el CSV correcto se obtuvo después de la actualización de la cuenta. Los intentos fallidos de ejecución no son errores de clasificación y se excluyen de estos recuentos.

El CSV publicado permite reproducir offline los recuentos y contrastes reportados, no reproducir el modelo entrenado. Un único intento objetivo por condición/versión, pruebas seleccionadas deliberadamente, cuatro versiones de referencia relacionadas y objetivos semánticos sujetos a criterio de diseño limitan la generalización. No se acredita rendimiento en un holdout independiente, atribución causal, éxito conversacional de extremo a extremo ni rendimiento con usuarios reales.

[Guía de evidencias públicas](../../results/public/README.es.md) · [Registro experimental](experiment_log.es.md)
