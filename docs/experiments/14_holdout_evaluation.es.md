# 14. Evaluación reservada de V1 (holdout)

[English version](14_holdout_evaluation.md) | [Índice de experimentos](README.es.md) | [Inicio del proyecto](../../README.es.md)

**Fecha:** 27 de diciembre de 2026 · **Estado:** finalizado, validado offline; sin promoción ni reentrenamiento.

## 1. Diseño y congelación previa

Tras cerrar la optimización exploratoria en el [experimento 13](13_certificate_delivery_boundary_analysis.es.md), se conservó V1 como versión de referencia antes de observar resultados del holdout. La elección no fue un ajuste posterior a estos datos. El objetivo fue poner a prueba el reconocimiento de solicitudes nuevas frente al material de desarrollo disponible, no volver a mejorar la exactitud del benchmark conocido.

El inventario privado recuperado del snapshot de V1 (22 de diciembre) verificó 36 intents, 426 frases de entrenamiento, 52 casos del benchmark contextualizado y 384 textos históricos distintos extraídos de 95 fuentes locales. La unión normalizada produjo 584 textos distintos. La normalización aplica NFKD, casefold, eliminación de diacríticos y puntuación y colapso de espacios. Los 40 textos objetivo son únicos entre sí y no coinciden bajo esa normalización con el inventario. Se revisaron también semejanzas textuales de forma descriptiva; no se afirma independencia semántica absoluta ni cobertura de todas las interacciones históricas.

El [plan congelado](../../data/evaluation/nlu_holdout_v1_2026-12-27.csv) contiene 35 casos dentro del dominio (uno por cada intent con frases de entrenamiento) y cinco casos fuera de alcance o ambiguos con NO_MATCH esperado. Default Negative Intent queda excluido: no tiene ejemplos de entrenamiento ni rutas directas en el snapshot. Hay 34 casos single-turn y seis multiturn. Los siete turnos de preparación utilizan frases conocidas, no enunciados nuevos. Cinco casos de selección de profesional requieren un turno previo y el caso de procedimiento (HU009) requiere dos. La auditoría del snapshot no encontró referencias directas a intents sin resolver ni grupos de rutas; los ámbitos directos planificados se verificaron offline, no se dedujo éxito de fulfillment.

Se fijaron los textos, etiquetas, versión y regla de puntuación antes de las llamadas. El runner validó las huellas del plan y del inventario y exigió aprobación explícita de la huella del plan, tras un dry run sin solicitudes. Se realizaron dos ejecuciones sobre la misma V1, cada caso en una sesión nueva, conservando la sesión durante sus turnos de preparación. Se deshabilitaron webhooks a través del runner versionado existente. La repetición mide estabilidad dentro de esa versión, no dos muestras nuevas ni dos entrenamientos.

- **Éxito del caso:** preparación correcta (intent, tipo INTENT y página esperada, cuando proceda) y target correcto. Si falla la preparación, no se ejecuta el target y el caso cuenta como fallo.
- **Target correcto:** igualdad exacta de etiqueta y tipo INTENT; para NO_MATCH se exige tipo NO_MATCH. Se preserva el espacio final de `Seguimiento derivación `.
- **Exactitud del target ejecutado:** targets correctos / targets ejecutados; se informa separada del éxito del caso. No se puntúa la página final, respuesta, extracción de entidades ni realización de la tarea.

| Artefacto fijado | SHA-256 |
|---|---|
| JSON canónico de configuración de V1 | `4c76f6b6098071d6891c2ee06d568c33703375d93a87984f25cb2c9be4cc17f5` |
| Inventario privado de referencia (bytes) | `ac5e3b34e41a2bfbd20ec89b73a40324f8a504786a6c44b5c49122347c50fcaa` |
| Plan CSV congelado (bytes; UTF-8 con BOM, LF) | `82a0e3735a03712dddae1d926bf8e25d490e56787a2656cc070d8e2d978c2507` |

Las huellas no identifican ni verifican pesos del modelo. El runner registra la versión solicitada, no una huella de los parámetros de inferencia del servicio.

## 2. Resultados por ejecución

El validador offline contrastó los dos CSV originales con el plan, comprobó los 40 IDs, las huellas, la ruta solicitada de V1 común, la regla de puntuación, páginas de preparación, indicadores, valores de confianza y recuento de llamadas. Las dos ejecuciones contienen 40 targets ejecutados, 7/7 turnos de preparación válidos y 47 llamadas a nivel de aplicación cada una. Son 80 registros archivo-caso correspondientes a **40 casos únicos**, y 94 llamadas en total, no 94 casos de evaluación.

| Medición | Run 1 | Run 2 |
|---|---:|---:|
| Éxito del caso (preparación + target) | 15/40 = 37,50 % | 15/40 = 37,50 % |
| Exactitud del target ejecutado | 15/40 = 37,50 % | 15/40 = 37,50 % |
| Single-turn | 13/34 = 38,24 % | 13/34 = 38,24 % |
| Multiturn | 2/6 = 33,33 % | 2/6 = 33,33 % |
| Dentro del dominio | 10/35 = 28,57 % | 10/35 = 28,57 % |
| NO_MATCH esperado (fuera de alcance o ambiguo) | 5/5 = 100 % | 5/5 = 100 % |
| Turnos de preparación válidos | 7/7 | 7/7 |
| NO_MATCH inesperado dentro del dominio | 22/35 | 22/35 |
| Confusión entre intents dentro del dominio | 3/35 | 3/35 |
| Solicitudes fuera de alcance/ambiguas asignadas a INTENT | 0/5 | 0/5 |

### Distribución descriptiva (Run 1)

| Familia | Aciertos/casos |
|---|---:|
| Saludo | 0/1 |
| Servicios de apoyo | 0/1 |
| Entrevistas | 3/7 |
| Contacto | 2/6 |
| Documentación | 0/5 |
| Inasistencias | 1/5 |
| Horarios | 1/5 |
| Derivaciones | 3/5 |
| Fuera de alcance o ambiguas | 5/5 |

La repetición arroja los mismos recuentos. Los 22 NO_MATCH inesperados constituyen 22/25 = 88 % de los errores. Los otros tres son confusiones entre intents. La métrica global incluye cinco NO_MATCH esperados correctos; la exactitud dentro del dominio se informa por separado para no ocultar la baja cobertura.

## 3. Estabilidad, confianza y análisis lingüístico

No cambiaron las etiquetas seleccionadas, los tipos de coincidencia, las páginas devueltas ni los campos de preparación (0/40 casos emparejados para cada comparación). Solo cambió una celda de confianza de target: HU007, de 0,8009913564 a 0,7939800620 (diferencia absoluta 0,0070112944). Los CSV no son idénticos byte a byte. Esto demuestra estabilidad observada de etiquetas en estas dos ejecuciones, no determinismo universal.

| Caso | Intent esperado → predicho (ambas ejecuciones) | Confianza |
|---|---|---:|
| HU002 | Servicios de apoyo → Horario de clases | 0,586409 |
| HU004 | Entrevista Psicopedagogía → Contacto equipo de apoyo | 0,516771 |
| HU033 | Derivación interna → Derivación externa | 0,923371 |
| HU018 | Entrega de documentos → NO_MATCH | 0,676865 |

HU002 conecta apoyo con seguir las clases; el resultado se desplaza hacia horario. HU004 ocurre en el contexto correcto de selección de profesional, pero reconoce contacto en lugar de entrevista. HU033 explicita «del mismo colegio, sin salir del establecimiento» y aun así la etiqueta externa tiene confianza alta. HU018 pregunta por la oficina de entrega de un certificado ya obtenido, pero devuelve NO_MATCH pese a la confianza reportada. El contraste de estos valores con la métrica evidencia que la confianza no garantiza clasificación correcta; no se interpreta como probabilidad calibrada ni se infiere la puntuación de un intent subyacente en NO_MATCH. De los 22 NO_MATCH inesperados, 21 devuelven aproximadamente 0,3 y uno (HU018) 0,676865. Los cinco NO_MATCH esperados devuelven aproximadamente 0,3.

Todos los targets de documentación fallaron (0/5) y cuatro de seis targets multiturn fallaron pese a las preparaciones válidas. Se interpreta como un problema observado de reconocimiento en este conjunto, no como prueba de que la arquitectura o un único fenómeno lingüístico causen todos los fallos. La página activa no demuestra que se haya prestado el servicio solicitado. Los cinco NO_MATCH esperados no acreditan la calidad, privacidad o seguridad del texto de fallback; requieren QA conversacional.

## 4. Comparación y decisión

V1 obtuvo 35/52 (67,31 %) en el benchmark de desarrollo contextualizado. El holdout obtiene 15/40 (37,50 %), diferencia descriptiva de (15/40 − 35/52) × 100 = −29,81 puntos porcentuales. No es una comparación controlada de generalización: cambian la distribución de intents, dificultad, proporción de NO_MATCH y regla de puntuación (en holdout se exige preparación válida y tipo de coincidencia). No se afirma una degradación temporal del mismo modelo a partir de esa diferencia.

El holdout fue redactado con asistencia de IA, en el mismo proceso de trabajo que estudió el benchmark, y aprobado antes de las llamadas; su cobertura fue intencional; no es una muestra aleatoria ni ciega de consultas reales. Cada intent tiene un solo caso objetivo y el corpus histórico disponible podría no incluir todas las pruebas previas. No permite estimar la precisión por intent, inferir rendimiento poblacional ni establecer causalidad. La referencia congelada conserva sus limitaciones; no se promueve ni reentrena ninguna versión, no se retoca el holdout y no se despliega en producción. La siguiente fase evalúa el comportamiento conversacional de extremo a extremo, incluido fallback y escalamiento, sin reutilizar el resultado del holdout como objetivo de optimización.

## 5. Evidencia y reproducibilidad

- [Dataset congelado](../../data/evaluation/nlu_holdout_v1_2026-12-27.csv): 40 casos, 7 turnos de preparación previstos.
- [Proyección de predicciones](../../results/public/holdout_v1_predictions_2026-12-27.csv): 80 filas de las dos ejecuciones; se elimina únicamente `tested_flow_version` (ruta privada) y se añaden `run` y `version_id`. Se conservan los demás campos y valores exactos.
- [Resumen de validación](../../results/public/holdout_v1_run_validation_2026-12-27.csv): dos filas; métricas recalculadas y estabilidad frente a Run 1.
- [Preparador del inventario](../../src/prepare_holdout_reference.py), [runner de holdout](../../src/nlu_runner_holdout_v1.py) y [validador offline](../../src/validate_holdout_results.py). Los dos primeros requieren los artefactos privados correspondientes; la huella de inventario fija el archivo original archivado, que no se reconstruye necesariamente byte a byte si cambian las fuentes locales. El runner no realiza llamadas sin `--execute` y la huella aprobada.

Desde la raíz del repositorio, `python -m src.validate_holdout_results` comprueba el plan público, recalcula métricas y contrasta la estabilidad y el resumen sin credenciales. Con `--raw`, comprueba también los dos CSV originales archivados y la igualdad de la ruta solicitada (V1). La opción `--raw --export-dir NUEVA_CARPETA` regenera los dos CSV públicos sin sobrescribir archivos existentes. La modalidad pública no comprueba las rutas eliminadas, los bytes originales ni el inventario privado; no demuestra el estado actual del agente. La regla de fin de línea del plan preserva su huella al hacer checkout. No se añadieron solicitudes a la API para publicar.

| CSV | SHA-256 de sus bytes |
|---|---|
| Run 1 original | `fa340bb7442b7939c3c67b9964c3da37633ae4b3ff01d27add4afe668b2ae59c` |
| Run 2 original | `e925cae4e62a2a033d4a05160bafb9ff02945e20574e58639303cdca09f5a2b3` |
| Proyección pública (UTF-8, LF, campos entrecomillados) | `79d9522ea168fbb5efd1a0c85eda27e7b9c442a309187f30c5bc6e5d2fb14ca1` |
| Resumen público (UTF-8, LF, campos entrecomillados) | `309c96bb06076c82ab726f997f1507e000664a2546c1bb5bd3e887b369526500` |

Los originales, inventario privado, snapshots de configuración y credenciales quedan fuera de GitHub. Los 80 registros del holdout se mantienen separados de los 3.380 registros históricos de desarrollo y de los diagnósticos.
