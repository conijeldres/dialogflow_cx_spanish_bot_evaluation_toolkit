# 12. Refinamiento de fronteras entre intents de documentación (−3)

[English version](12_documentation_intent_boundary_refinement.md) | [Índice de experimentos](README.es.md) | [Inicio del proyecto](../../README.es.md)

**Fecha:** 22 de diciembre de 2026 · **Estado:** finalizado y validado offline; candidatas no promovidas.

## 1. Hipótesis y diseño experimental

El [diagnóstico anterior](11_documentation_intent_boundary_analysis.es.md) mostró errores sistemáticos en el solapamiento entre documentación general y requisitos documentales específicos. La hipótesis fue que acotar el intent genérico `Documentación` podría favorecer la selección de `Documentos requeridos` sin añadir ejemplos del benchmark de desarrollo. Se comparó la intervención con las cuatro versiones históricas de referencia (V1, V4, V5, V6), utilizando el [plan de pruebas contextualizado](../../data/evaluation/nlu_test_plan_contextualized.csv) sin modificaciones: 48 casos single-turn y cuatro multiturn.

Se seleccionaron tres frases de entrenamiento existentes, sin anotaciones, para eliminarlas únicamente de `Documentación`:

- «¿Qué papeles tengo que llevar?»
- «Necesito saber qué documentos debo presentar»
- «¿Debo llevar algún documento?»

La auditoría dry run confirmó una ocurrencia exacta de cada una en ese intent, ninguna coincidencia exacta en otros intents y la conservación de los controles del menú general y de las frases específicas. No se añadió ninguna frase. Se mantuvo deliberadamente el duplicado exacto «Quiero saber qué documentos piden» en ambos intents documentales. El intent general pasó de 25 a 22 frases y `Documentos requeridos` conservó sus 17. El total planificado pasó de 426 a 423 frases en 36 intents.

## 2. Auditoría de configuración y detención controlada

El borrador anterior al cambio coincidía con el JSON de configuración devuelto para V1. Se guardó un checkpoint privado. Una única actualización del intent respondió correctamente, pero falló la comparación estricta posterior con la configuración simulada. El script se detuvo sin reintentar, entrenar explícitamente el borrador ni restaurarlo automáticamente.

La comprobación forense offline posterior identificó dos diferencias con respecto al resultado simulado:

1. El campo derivado `numTrainingPhrases` pasó del valor esperado desactualizado de 25 al recuento real de 22.
2. Los 34 atributos `auto: true` de las partes de las frases conservadas estaban ausentes en la configuración devuelta.

Coincidieron los 22 textos conservados, su orden, la segmentación de partes y los IDs de parámetros. Los demás intents, páginas, flujo y campos restantes no cambiaron en el JSON comparado. Tras corregir el recuento y eliminar exactamente esos 34 atributos en el snapshot simulado, este coincidió por completo con el observado. Se trata de un cambio de metadatos observado, no de una demostración de que dichos atributos sean irrelevantes para el entrenamiento. Por tanto, la intervención consiste en eliminar tres frases **con un cambio de metadatos concomitante**, no en una eliminación perfectamente aislada.

| Snapshot de configuración | SHA-256 registrada en la auditoría local |
|---|---|
| Borrador original equivalente a V1 | `4c76f6b6098071d6891c2ee06d568c33703375d93a87984f25cb2c9be4cc17f5` |
| Eliminación simulada | `09f0a87c61a385b2e23717cad48360478637ac17d7a4beadc1ef59940f2ba1c4` |
| Configuración observada tras actualizar | `7d6a60238caf5adfe4f7b4c5cd3cf51ae91e2461c3b91df93e30756f34cd4b20` |

Tras revisar este delta exacto se crearon por separado cuatro versiones (V15–V18). Todas devolvieron el estado SUCCEEDED y la misma huella de configuración observada aprobada. V1 permaneció inalterada en las comprobaciones registradas. Las huellas corresponden a la configuración devuelta, no a los pesos ni al estado del modelo entrenado. No se realizó despliegue en producción.

## 3. Integridad de la evaluación y repetibilidad

El validador local offline contrastó 16 CSV (8 versiones × 2 ejecuciones × 52 casos = 832 registros archivo-caso) con los mismos IDs, textos, intents esperados, modalidades y textos de preparación. Verificó metadatos de versión e identidad común del flujo, igualdad de etiquetas frente al indicador de acierto y límites de confianza. Todas las ejecuciones conservaron metadatos de versión. No hubo cambios en el intent seleccionado entre las dos ejecuciones de ninguna de las ocho versiones (0/416 casos emparejados, incluidos 0/208 pares de candidatas). Tampoco cambió el intent o la página de preparación. Esto acredita estabilidad de etiquetas, no identidad de las puntuaciones de confianza; los logs compartidos incluyen pequeñas diferencias de confianza.

La métrica principal sigue siendo la exactitud del intent final. Adicionalmente, la validez de la preparación multiturn exige `Entrevistas` y la página `Seleccionar profesional entrevista` tras el texto de preparación; esta comprobación no acredita destino final ni fulfillment correctos. Los 32 turnos de preparación de cada cohorte fueron válidos entre las dos ejecuciones; preparación e intent final fueron correctos conjuntamente en 28/32 turnos de referencia y 30/32 de candidatas. Se conserva la regla histórica de puntuación para poder comparar.

## 4. Resultados del benchmark

Cada fila presenta el mismo recuento de aciertos en las ejecuciones 1 y 2. Los totales por cohorte utilizan únicamente la primera.

| Versión | Cohorte | Aciertos / 52 | Exactitud | Single-turn / 48 | Multiturn / 4 |
|---|---|---:|---:|---:|---:|
| V1 | Referencia | 35 | 67,31 % | 31 | 4 |
| V4 | Referencia | 29 | 55,77 % | 26 | 3 |
| V5 | Referencia | 31 | 59,62 % | 28 | 3 |
| V6 | Referencia | 33 | 63,46 % | 29 | 4 |
| V15 | Candidata | 35 | 67,31 % | 31 | 4 |
| V16 | Candidata | 34 | 65,38 % | 30 | 4 |
| V17 | Candidata | 33 | 63,46 % | 30 | 3 |
| V18 | Candidata | 34 | 65,38 % | 30 | 4 |

| Métrica | Referencia | Candidatas |
|---|---:|---:|
| Global | 128/208 (61,54 %) | 136/208 (65,38 %) |
| Single-turn | 114/192 (59,38 %) | 121/192 (63,02 %) |
| Multiturn (intent final) | 14/16 (87,50 %) | 15/16 (93,75 %) |
| Siempre correctos (de 52 casos) | 27 | 30 |
| Corrección variable | 9 | 6 |
| Siempre incorrectos | 16 | 16 |

Mejora neta: ocho combinaciones caso/versión correctas, es decir, (136 − 128) / 208 × 100 = **+3,85 puntos porcentuales**. Mejoraron ocho IDs de caso y empeoraron seis (+17 y −9 en recuentos de versiones correctas). Solo 23 de los 27 casos anteriormente siempre correctos mantuvieron esa condición en las cuatro candidatas, pese al mayor resultado agregado. V15 iguala a V1; ninguna candidata individual supera su puntuación. En comparación con las cohortes previas de contacto humano +3 (128/208) y horario de atención +3 (124/208), este es el mayor resultado agregado de cuatro versiones observado hasta ahora.

## 5. Análisis lingüístico de errores y regresiones

| Caso | Texto original | Intent esperado | Referencia → candidatas | Resultado de las candidatas |
|---|---|---|---:|---|
| TU022 | ¿Qué papeles piden para hacer la derivación? | Documentos requeridos | 0/4 → 0/4 | Seguimiento derivación (4/4) |
| TU023 | Me solicitaron un certificado, ¿dónde se entrega? | Entrega de documentos | 4/4 → 0/4 | NO_MATCH (V15); Certificados e informes (V16–V18) |
| TU024 | ¿Hay que llevar algo para la entrevista? | Documentos requeridos | 0/4 → 0/4 | NO_MATCH (4/4) |
| TU025 | No cacho qué documentos tengo que presentar | Documentos requeridos | 0/4 → 4/4 | Documentos requeridos (4/4) |

Las cuatro versiones de referencia asignaron TU025 a `Documentación`; las cuatro candidatas lo asignaron a `Documentos requeridos` en ambas ejecuciones. La confianza en la primera ejecución fue 0,867, 0,767, 0,915 y 0,787 (V15–V18, redondeada a tres decimales). No se añadió ninguna expresión coloquial, por lo que el hallazgo respalda seguir investigando las fronteras semánticas entre intents, en lugar de atribuir el fallo original exclusivamente a la variación léxica chilena. No permite aislar el efecto de la eliminación respecto de los metadatos o la variabilidad entre entrenamientos.

TU022 continúa siguiendo el tema de derivación en lugar del objetivo de requisitos documentales, y TU024 sigue sin coincidencia. La pérdida de TU023 en todas las candidatas es una regresión relevante: la entrega de documentos era correcta en las cuatro referencias. El duplicado exacto de entrenamiento «Necesito entregar un certificado», compartido por `Certificado por inasistencia`, `Certificados e informes` y `Entrega de documentos`, motiva un diagnóstico separado de fronteras; no es el texto de TU023 ni prueba que el duplicado haya causado la regresión.

La lista completa de regresiones es TU002, TU005, TU017, TU023, TU030 y TU031. TU017 falla en V17 pese a una preparación válida. Los casos que mejoran son TU001, TU014, TU019, TU025, TU027, TU034, TU041 y TU050.

## 6. Decisión y limitaciones

Conservar V1 como referencia y V15–V18 como candidatas experimentales. No promover una candidata únicamente por la mejora agregada. Investigar primero la frontera entre entrega de documentos y certificados a partir de las evidencias existentes, antes de decidir si se justifican nuevas solicitudes a la API. Un futuro control de reescritura sin modificación textual podría ayudar a estudiar el efecto de los metadatos; no se ha realizado. Mantener el benchmark fijo y desarrollar un holdout independiente intacto antes de afirmar generalización.

Los resultados de referencia se recogieron en noviembre y los de las candidatas en diciembre; es una comparación histórica descriptiva, no un experimento aleatorizado contemporáneo. Cuatro versiones con configuración coincidente no garantizan entrenamientos independientes ni observaciones estadísticamente independientes. Las repeticiones evalúan estabilidad de etiquetas dentro de una versión, no reproducibilidad del entrenamiento. El mismo conjunto de desarrollo orienta la intervención y la mide. Ni los resultados ni la auditoría de configuración demuestran causalidad, éxito de extremo a extremo o impacto en usuarios reales.

## Evidencia y reproducibilidad offline

Se contrastaron los dos CSV derivados compartidos: los 52 IDs, recuentos por igualdad exacta de etiquetas, comprobaciones de modalidades y totales por ejecución, totales de cohortes y recuentos de preparación reportados coinciden. La salida de consola informó además las comprobaciones de configuración y preparación. Los 16 CSV originales y snapshots privados de configuración permanecen en local y no se han vuelto a inspeccionar independientemente para redactar este informe. Las huellas registradas permiten comprobar esas fuentes en local.

- [Comparación por caso entre versiones](../../results/public/documentation_boundary_cross_version_comparison_2026-12-22.csv) — 52 filas; texto original en español, etiqueta esperada, ocho etiquetas seleccionadas y recuentos de acierto por caso.
- [Resumen de validación por ejecución](../../results/public/documentation_boundary_csv_validation_2026-12-22.csv) — 16 filas; IDs de versión, nombres y SHA-256 de CSV originales, exactitud, preparación y estabilidad de predicciones.
- [Validador offline](../../src/validate_documentation_boundary_results.py) — script de biblioteca estándar; ejecutar desde la raíz del repositorio con `python -m src.validate_documentation_boundary_results` si se dispone de todos los CSV originales locales. Rechaza rutas de salida existentes. No llama a la API. Los CSV derivados públicos por sí solos permiten recalcular igualdad de etiquetas de la primera ejecución y agregados por cohorte, no volver a validar huellas originales, confianza de repeticiones ni páginas de preparación reales.

Ambos CSV públicos conservan todas las celdas de los archivos derivados compartidos, incluidos espacios finales de etiquetas, con campos CSV entrecomillados, codificación UTF-8 sin BOM y saltos LF. Las huellas siguientes distinguen los derivados compartidos de sus copias públicas normalizadas, no las huellas de las fuentes originales que contiene el resumen de validación.

| Archivo | Filas | SHA-256 compartido | SHA-256 público LF |
|---|---:|---|---|
| [documentation_boundary_cross_version_comparison_2026-12-22.csv](../../results/public/documentation_boundary_cross_version_comparison_2026-12-22.csv) | 52 | `b00ad1e2e8ac342a31143d74efffb5c793fe743aab679583e3a94e507cd479aa` | `10cd39bf0cf0333a25a7bac1af6643fc9d85700d3e123cce2bba2e29850c2661` |
| [documentation_boundary_csv_validation_2026-12-22.csv](../../results/public/documentation_boundary_csv_validation_2026-12-22.csv) | 16 | `05dbc1dbe940771cfaed245358d78ac95c5e52a9c1402b30cfea435b4e867623` | `618e5bbe92d3385fd6ab0fc9d8241393a61a5965786434929007a6c9c134addd` |

La nueva evidencia es independiente del inventario del 17 de diciembre y de las pruebas controladas del experimento 11. No se realizaron cambios adicionales en el agente ni llamadas a la API durante la validación offline o preparación de este informe.
