# 13. Análisis de fronteras entre entrega de documentos y certificados

[English version](13_certificate_delivery_boundary_analysis.md) | [Índice de experimentos](README.es.md) | [Inicio del proyecto](../../README.es.md)

**Fecha:** 27 de diciembre de 2026 · **Estado:** diagnóstico de solo lectura finalizado; ninguna candidata promovida.

## Objetivo y evidencia histórica

El [experimento 12](12_documentation_intent_boundary_refinement.es.md) mejoró el resultado agregado de desarrollo de cuatro versiones de 128/208 (61,54 %) a 136/208 (65,38 %), pero TU023 («Me solicitaron un certificado, ¿dónde se entrega?») pasó de 4/4 a 0/4 versiones correctas. Este diagnóstico estudia si la elección del sustantivo que designa el documento y la explicitación de la finalidad comunicativa se asocian con la selección de intents. No modifica datos de entrenamiento ni rutas.

La auditoría estructural del 22 de diciembre registró 10 frases y 2 partes anotadas en `Entrega de documentos`, 14 y 16 en `Certificados e informes`, y 11 y 12 en `Certificado por inasistencia` (35 frases y 30 partes anotadas en total). Los tres tenían la frase exacta «Necesito entregar un certificado» y rutas directas de intent sin condición a nivel de flujo. El fulfillment de la primera informa sobre canales de entrega; el de la segunda, sobre certificados/informes aceptados y presentación; y el de la tercera, sobre antecedentes que respaldan una ausencia. Estos solapamientos temáticos son posibles fuentes de ambigüedad, no mecanismos causales demostrados. Las [pruebas de duplicados del 17 de diciembre](10_duplicate_training_phrase_audit.es.md) seleccionaron `Entrega de documentos` en las cuatro referencias para el duplicado, con confianza 1,0; el duplicado no es TU023. La auditoría histórica no constituye un nuevo snapshot cloud.

## Protocolo

Ocho condiciones en V1/V4/V5/V6 y V15–V18 (8 × 8 = 64 llamadas detect a nivel de aplicación, una por condición/versión, sesiones nuevas, Start Page al inicio). Se utiliza el runner parametrizado existente con versiones solicitadas explícitamente y webhooks deshabilitados. No se modificó entrenamiento, intents, rutas, versiones ni despliegue. C01 es solo de observación por sus tres propietarios exactos históricos. C02–C04 son controles de entrenamiento exactos; el resto son condiciones diagnósticas seleccionadas, no un holdout. La coincidencia semántica exige tanto el tipo de match INTENT como la igualdad con el objetivo predefinido; NO_MATCH no constituye coincidencia. No se calcula una exactitud global de pruebas mixtas.

## Resultados

| ID | Expresión original | Objetivo semántico | Referencia | Candidatas |
|---|---|---|---:|---:|
| C01 | Necesito entregar un certificado | Observar duplicado | Entrega 4/4 | Entrega 4/4 |
| C02 | ¿Dónde entrego los documentos? | Entrega de documentos | 4/4 | 4/4 |
| C03 | ¿Dónde puedo pedir un certificado de notas? | Certificados e informes | 4/4 | 4/4 |
| C04 | ¿Cómo entrego un certificado por inasistencia? | Certificado por inasistencia | 4/4 | 4/4 |
| TU023 | Me solicitaron un certificado, ¿dónde se entrega? | Entrega de documentos | 4/4 | 0/4 |
| C05 | Me solicitaron un documento, ¿dónde se entrega? | Entrega de documentos | 3/4 | 1/4 |
| C06 | Me solicitaron un certificado para justificar una inasistencia, ¿dónde se entrega? | Certificado por inasistencia | 4/4 | 4/4 |
| C07 | ¿Qué certificados acepta el colegio? | Certificados e informes | 4/4 | 4/4 |

C01 seleccionó `Entrega de documentos` con confianza reportada 1,0 en las ocho versiones; **no** se puntúa como acierto. Las 24 pruebas de controles exactos C02–C04 fueron correctas. C02 y C04 obtuvieron confianza 1,0 en todas las versiones; C03 presentó variación en la confianza pese a las etiquetas correctas.

| Versión | TU023 | C05 | Página resultante en C05 |
|---|---|---|---|
| V1 | Entrega de documentos | Entrega de documentos | Start Page |
| V4 | Entrega de documentos | Documentación | Opciones de documentación |
| V5 | Entrega de documentos | Entrega de documentos | Start Page |
| V6 | Entrega de documentos | Entrega de documentos | Start Page |
| V15 | NO_MATCH | Documentación | Opciones de documentación |
| V16 | Certificados e informes | Documentación | Opciones de documentación |
| V17 | Certificados e informes | Entrega de documentos | Start Page |
| V18 | Certificados e informes | Documentación | Opciones de documentación |

La etiqueta seleccionada para TU023 en cada una de las ocho versiones coincide con la comparación entre versiones del experimento 12. Sustituir únicamente *certificado* por *documento* en C05 cambia la distribución de las candidatas: de tres coincidencias con certificados y un NO_MATCH a tres coincidencias con documentación genérica y una con entrega. En referencia, el mismo cambio reduce las versiones correctas de cuatro a tres. Así, la sustitución nominal modifica las etiquetas observadas, pero no recupera sistemáticamente el objetivo de entrega. Las cuatro selecciones de `Documentación` en C05 (una referencia, tres candidatas) finalizan además en `Opciones de documentación`, frente a Start Page en las cuatro selecciones de entrega. Es un resultado de página medido, no una evaluación de fulfillment de extremo a extremo. TU023 finaliza en Start Page en las ocho pruebas.

Añadir explícitamente la finalidad «para justificar una inasistencia» en C06 selecciona el intent de certificado por inasistencia en las ocho versiones. C07 identifica igualmente la categoría de certificados en las ocho. Estos contrastes son compatibles con sensibilidad a señales léxicas y finalidad comunicativa. No establecen un mecanismo interno del clasificador ni demuestran que el duplicado triple causara la regresión.

## Decisión al finalizar la optimización exploratoria NLU

No realizar otro cambio de entrenamiento únicamente para recuperar TU023. Los propietarios exactos y los controles exactos correctos no acreditan generalización robusta, mientras que la eliminación previa en el intent general sufrió un cambio de metadatos y afectó a otros intents. Conservar V1 como referencia y V15–V18 como candidatas experimentales; no promover ninguna. Para la próxima evaluación independiente se recomienda congelar V1: V1 y V15 obtienen 35/52 en el benchmark de desarrollo; comparar sus aciertos por caso revela 34 aciertos compartidos, TU023 correcto solo en V1 y TU025 correcto solo en V15. En este diagnóstico focalizado V1 también clasifica correctamente C05 y V15 no. Es una recomendación de selección conservadora basada en la evidencia de desarrollo disponible, no una afirmación de rendimiento superior en holdout ni un despliegue en producción. Requiere acuerdo antes de ejecutar la evaluación independiente. Para evaluar una versión inmutable explícita no es necesario cargar, restaurar ni entrenar el borrador actual.

Siguiente etapa: predefinir un holdout intacto y realizar QA conversacional de extremo a extremo sobre la versión seleccionada. Mantener casos de desarrollo y paráfrasis diagnósticas separados del holdout y no ajustar el modelo con sus errores. Una sola prueba objetivo por condición/versión y versiones históricamente relacionadas limitan las conclusiones sobre generalización e independencia.

## Evidencia y privacidad

- [CSV diagnóstico público de 64 filas](../../results/public/certificate_delivery_controlled_probes_2026-12-27.csv): todas las combinaciones condición/versión aparecen una única vez; se contrastaron las definiciones exactas, objetivos semánticos, etiquetas, límites de confianza, tipos de match, indicadores de observación y estados de acierto con el script y la consola. Registros: 48 OK, 8 FAIL y 8 OBSERVE (solo recuentos de estados).
- Fuente privada: `results/certificate_delivery_controlled_probes_2026-12-27.csv`; SHA-256 `a88d9112dd91ddbb42698391efacfa5755cada05314c4fa09de24a9621856031`. Se verificó la identidad común del flujo y el sufijo de versión correcto en las rutas solicitadas; esto comprueba metadatos de solicitud registrados, no el backend entrenado seleccionado mediante una auditoría independiente del servidor.
- SHA-256 de la proyección pública: `16b7e98ac1330d0b3681d43880d31f420d525890d16bf11b6ec591f6fb2973fc` (UTF-8 sin BOM, LF y todos los campos CSV entrecomillados). Solo se eliminó `tested_flow_version`, que incluye identificadores de proyecto/agente cloud. Los otros 15 campos y 64 filas coinciden celda por celda con la fuente adjunta; no se publican sesiones, credenciales ni exportaciones cloud originales.
- [Runner de pruebas](../../src/probe_certificate_delivery_boundary.py): modo por defecto de previsualización offline; `--execute --output` explícito ejecuta llamadas reales y rechaza sobreescribir resultados existentes. El análisis offline y la preparación de la publicación no realizaron nuevas llamadas a la API.
- Evidencia anterior: [experimento 10](10_duplicate_training_phrase_audit.es.md), [experimento 11](11_documentation_intent_boundary_analysis.es.md) y [comparación por caso del experimento 12](../../results/public/documentation_boundary_cross_version_comparison_2026-12-22.csv). Auditoría histórica local `documentation_intents_diagnostic_2026-12-22.txt`, SHA-256 `64d66f9ccd00f24c70b7f520e185d319bc029511c5ff94107832856f70b708b5`.
