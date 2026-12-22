# Glosario técnico bilingüe

[English version](glossary.md) | [Inicio del proyecto](../README.es.md) | [Índice de experimentos](experiments/README.es.md)

Definiciones de trabajo del proyecto. Se conservan los términos técnicos en inglés cuando corresponden a etiquetas, nombres de campos o conceptos del entorno.

| English | Español | Definición |
|---|---|---|
| Intent | Intención (intent) | Objetivo del usuario representado mediante una etiqueta de clasificación. |
| Training phrase | Frase de entrenamiento | Expresión de ejemplo asociada a un intent. |
| Utterance | Expresión de usuario | Texto presentado como ejemplo de entrenamiento o entrada de prueba; su función depende del conjunto. |
| Entity / parameter | Entidad / parámetro | Una entidad define una categoría de información extraíble; un parámetro almacena un valor con nombre utilizado en la conversación. |
| Annotation | Anotación | Segmento marcado de una frase asociado a un parámetro o tipo de entidad en los datos de entrenamiento. |
| Flow / page | Flujo / página | Estructura y estado de la conversación dentro del agente. |
| Transition route / intent scope | Ruta de transición / ámbito de intent | Ruta que puede estar habilitada en un estado conversacional; un ámbito compartido indica competencia potencial, no coincidencia garantizada. |
| Fallback / NO_MATCH | Fallback / ausencia de coincidencia | Fallback es un comportamiento de gestión; NO_MATCH es la etiqueta del benchmark para respuestas sin coincidencia de intent con nombre. Un NO_MATCH esperado puede ser correcto. |
| Single-turn / multiturn | Un turno / varios turnos | Una entrada en una sesión nueva, o entradas de preparación y objetivo que comparten sesión. |
| Intent accuracy | Exactitud de intent | Predicciones correctas del intent final divididas por todos los casos evaluados del benchmark. |
| Precision / recall / F1 | Precisión / exhaustividad / F1 | Para una clase de intent: VP/(VP+FP), VP/(VP+FN) y su media armónica, respectivamente. Son métricas distintas de accuracy. |
| Confidence | Confianza | Puntuación de coincidencia reportada; no se asume que sea una probabilidad calibrada de acierto. |
| Development benchmark | Benchmark de desarrollo | Conjunto fijo consultado durante la mejora iterativa; en este proyecto, 52 casos. |
| Holdout | Conjunto de prueba independiente | Datos de evaluación mantenidos al margen de las decisiones de desarrollo. |
| Version / replica | Versión / réplica | Versión guardada de un flujo; se pueden comparar versiones creadas de forma independiente con configuraciones documentadas coincidentes. |
| Repeatability / cross-version variability | Repetibilidad / variabilidad entre versiones | Concordancia entre consultas repetidas a una versión frente a diferencias entre artefactos de versión. |
| Improvement / regression | Mejora / regresión | Transiciones de incorrecto a correcto y de correcto a incorrecto para el mismo caso. |
| Controlled probe | Prueba controlada (probe) | Consulta de diagnóstico focalizada para contrastar una hipótesis concreta, no un sustituto del benchmark global. |
| Duplicate group | Grupo de duplicados | Expresiones de entrenamiento idénticas o normalizadas presentes en más de un intent. |
| SHA-256 / evidence inventory | SHA-256 / inventario de evidencias | Huella criptográfica e inventario utilizados para comprobar integridad de artefactos fuente, no para demostrar independencia de ejecuciones. |

Referencias internas: [metodología](evaluation_methodology.es.md), [métricas](evaluation_metrics_es.md), [evidencias públicas](../results/public/README.es.md).
