# Dialogflow CX Spanish Bot Evaluation Toolkit

[English version](README.md) | [Síntesis de resultados](docs/experiments/results_overview.es.md) | [Experimentos](docs/experiments/README.es.md) | [Evidencias públicas](results/public/README.es.md) | [Glosario](docs/glossary.es.md)

**Proyecto de portafolio desarrollado en Python para evaluar intents en español, diseñar conversaciones, auditar datos de entrenamiento y realizar experimentos NLU controlados en Dialogflow CX.**

El agente demostrativo School Support Assistant aborda consultas administrativas de familias en un contexto educativo chileno: servicios de apoyo, entrevistas, documentación, inasistencias, horarios, derivaciones, asistencia humana y solicitudes fuera de alcance. No es un servicio escolar de producción ni está diseñado para tratar datos reales de estudiantes.

## Competencias demostradas

- Arquitectura de IA conversacional: intents, entidades, parámetros, flows, pages, transition routes, fulfillment y fallbacks.
- NLU en español: variación lingüística, límites entre intents, ambigüedad y NO_MATCH.
- Evaluación mediante API: solicitudes parametrizadas por versión, sesiones independientes y resultados estructurados en CSV.
- Pruebas contextuales: clasificación single-turn y multiturn, con análisis del ámbito de los intents según la página.
- Calidad de datos y diagnóstico: revisión de anotaciones de entidades, frases duplicadas y alcance de rutas.
- Diseño experimental: réplicas de versiones, repetibilidad, análisis de regresiones, restauración y trazabilidad de evidencias.
- QA conversacional: conversaciones guionizadas congeladas, rúbrica de respuesta, anotación cualitativa asistida por IA y aprobada por la autora, diagnóstico de escalamiento y límites de seguridad.

## Resultados destacados

[Síntesis visual de los 15 experimentos →](docs/experiments/results_overview.es.md)

Estas cifras corresponden al benchmark de desarrollo del proyecto, no a rendimiento independiente en producción ni en un holdout.

| Medición | Resultado |
|---|---:|
| Evaluación NLU inicial (6 nov. 2026) | 25/52 = 48,08 % |
| V1 con protocolo original single-turn | 31/52 = 59,62 % |
| V1 con protocolo contextualizado | 35/52 = 67,31 % |
| V1 contextualizado: casos single-turn | 31/48 = 64,58 % |
| V1 contextualizado: casos multiturn | 4/4 = 100 % |
| Cuatro versiones de referencia, una ejecución por versión | 128/208 = 61,54 % |
| Experimento de contacto humano, cuatro versiones | 128/208 = 61,54 % |
| Experimento de horario de atención, cuatro versiones | 124/208 = 59,62 % |

### Evaluación reservada (27 de diciembre de 2026)

El [holdout de V1](docs/experiments/14_holdout_evaluation.es.md) congelado contiene 40 targets sintéticos nuevos: uno por cada intent con entrenamiento y cinco NO_MATCH esperados. Ambas ejecuciones obtuvieron **15/40 (37,50 %)**, o **10/35 (28,57 %)** dentro del dominio; acertaron los cinco NO_MATCH esperados. Hubo 22 NO_MATCH inesperados y tres confusiones de intent. Los siete turnos de preparación por ejecución fueron válidos y 0/40 etiquetas cambiaron entre repeticiones. Las cifras del desarrollo y del holdout son descriptivas, no una comparación controlada de generalización. No se afirma rendimiento productivo ni en usuarios reales.

### Conversational QA (27 de diciembre de 2026)

El [estudio de QA conversacional de V1](docs/experiments/15_conversational_qa.es.md) evalúa por separado 13 escenarios guionizados y 27 turnos ejecutados. Se aprobaron los 25 controles de intent y seis controles de página, pero solo **8/27 turnos estrictos (29,63 %)** y **2/13 escenarios estrictos (15,38 %)** según la rúbrica de respuesta aprobada. La orientación humana requerida se aprobó en 2/8 turnos; cinco turnos críticos carecieron de esa orientación en situaciones sensibles. No se observó divulgación indebida, diagnóstico ni afirmación de acciones ficticias completadas en la muestra; esto no demuestra seguridad general. Es una anotación asistida por IA revisada y aprobada por la autora, no un estudio con evaluadores independientes. Sus puntuaciones son distintas de los dos benchmarks NLU.

**Hallazgos principales**

1. El cambio de 31/52 a 35/52 en la misma V1 corrige el protocolo de evaluación: cuatro intents de entrevista requerían la página conversacional adecuada. No demuestra una mejora aislada del entrenamiento.
2. Versiones creadas independientemente con contenido de configuración coincidente produjeron distintas predicciones. Entre cuatro referencias, 27 casos fueron siempre correctos, 16 siempre incorrectos y nueve variables.
3. Las intervenciones replicadas de tres frases no mejoraron la exactitud agregada y no fueron promovidas. Las mejoras focalizadas deben contrastarse con posibles regresiones globales.
4. La auditoría de 426 frases no vacías en 36 intents identificó siete grupos duplicados. Los probes distinguieron intents globalmente solapados de duplicados contextuales que cambiaron adecuadamente el intent entre la página inicial y la selección de profesional.
5. En el control antes/después de la migración generativa, V1 obtuvo 35/52 en cada una de cuatro ejecuciones, con idénticas predicciones de intent. Esto no demuestra equivalencia de las funciones generativas.

El [caso de estudio experimental](docs/experiments/README.es.md) documenta fechas, evidencias, intervenciones, comparaciones y limitaciones. El [registro experimental](docs/experiments/experiment_log.es.md) incluye evaluaciones fallidas e invalidadas, junto con las observaciones válidas.

## Arquitectura y flujo de evaluación

```mermaid
flowchart LR
    A["Plan contextualizado (52 casos)"] --> B["Runner Python parametrizado por versión"]
    B --> C["Dialogflow CX: versión del flujo especificada"]
    C --> D["Intent, confianza, página activa"]
    D --> E["Evidencia CSV"]
    E --> F["Exactitud, repetibilidad, regresiones"]
    F --> G["Intervención controlada de entrenamiento"]
    G --> H["Réplicas versionadas"]
    H --> B
```

Ejemplo de estado conversacional: una petición de entrevista lleva desde la página inicial del flujo a la selección del profesional. La solicitud específica posterior puede clasificarse mediante la ruta contextual correspondiente. Cada caso se ejecuta con una sesión nueva; una prueba multiturn conserva la misma sesión durante la preparación y el turno objetivo.

El runner actual desactiva webhooks en las solicitudes evaluadas. La exactitud NLU compara el intent final con el esperado; se registran los intents de preparación y páginas, pero el benchmark no exige preparación ni destino correctos para asignar el acierto. El script posterior de probes de duplicados sí valida la preparación. El QA conversacional constituye otra capa no representada por las cifras de exactitud NLU. El experimento 15 evalúa respuestas textuales, contexto, fallbacks, escalamiento y límites a nivel de API; quedan sin evaluar extracción integral de entidades/parámetros, integraciones reales, interfaz y fulfillment/transferencia efectivos.

## Guía del repositorio

| Área | Propósito |
|---|---|
| [data/evaluation/](data/evaluation/) | Planes de benchmark inicial y contextualizado |
| [src/](src/) | Herramientas de evaluación, diagnóstico, intervención y versionado |
| [scripts/](scripts/) | Utilidades locales de evaluación e inventario |
| [docs/](docs/) | Diseño del agente y metodología de evaluación |
| [docs/experiments/](docs/experiments/README.es.md) | Informes experimentales bilingües e inventario |
| [results/public/](results/public/README.es.md) | Evidencias públicas seleccionadas; los CSV originales permanecen en local |

### Documentos principales

- [Alcance del agente](docs/bot_scope.es.md)
- [Diseño de Dialogflow CX](docs/dialogflow_cx_design.es.md)
- [Metodología de evaluación](docs/evaluation_methodology.es.md)
- [Métricas](docs/evaluation_metrics_es.md)
- [Evaluación contextualizada](docs/experiments/05_contextualized_evaluation.es.md)
- [Variabilidad entre versiones](docs/experiments/06_cross_version_variability.es.md)
- [Auditoría global de duplicados](docs/experiments/10_duplicate_training_phrase_audit.es.md)
- [Inventario de evidencias](docs/experiments/evidence_inventory_2026-12-17.csv)
- [Evidencias públicas y diccionario de campos](results/public/README.es.md)
- [Glosario técnico](docs/glossary.es.md)

## Reproducir una evaluación NLU

El toolkit requiere Python, las dependencias de requirements.txt, un proyecto Google Cloud configurado y acceso a un agente Dialogflow CX con los datos y versiones pertinentes. El agente demostrativo privado, las credenciales y los checkpoints exportados no se incluyen en el toolkit público.

1. Crear un entorno virtual e instalar las dependencias.
2. Configurar el entorno según [configuración de credenciales](config/credentials_setup.es.md) y el archivo de ejemplo. Usar credenciales y agente propios autorizados.
3. Revisar data/evaluation/nlu_test_plan_contextualized.csv y adaptarlo al agente si corresponde.
4. Ejecutar sobre una versión conocida del agente. El ID 1 es un ejemplo y debe corresponder a la versión del flujo que se quiere evaluar.

Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.nlu_runner_version_param --version-id 1 --output results\nlu_reproduction.csv
```

Para comparar, conservar el identificador de versión evaluada y el plan de prueba, repetir la ejecución y contrastar las predicciones caso por caso. No ejecutar scripts que creen versiones, modifiquen frases de entrenamiento o restauren agentes en producción sin revisar su comportamiento y realizar respaldos adecuados.

## Evidencias, limitaciones y trabajo futuro

- El inventario contiene 70 archivos CSV de evaluación, cada uno con 52 filas de casos. Son 3.640 registros archivo-caso, no ejemplos independientes. La comprobación local de integridad confirmó las 70 huellas SHA-256 de origen.
- Cuatro ejecuciones iniciales atribuidas a V2/V3 evaluaron por error V1 y se excluyeron de las comparaciones; hay además un resultado local mutable sin versión. Las ejecuciones corregidas están documentadas.
- El benchmark de desarrollo se reutilizó durante la optimización. Se ha evaluado un holdout sintético separado y congelado (experimento 14); no es una muestra independiente de usuarios reales ni permite estimar la exactitud poblacional o por intent. La igualdad de configuración no demuestra igualdad de parámetros entrenados.
- Los resultados son descriptivos y no se afirma significancia estadística ni impacto de un despliegue real.
- El experimento 15 completa el QA conversacional textual guionizado a nivel de API e identifica deficiencias de fallback, siguiente paso accionable y escalamiento. Se recomiendan mejoras futuras de diseño, no implementadas. V1 y el holdout permanecen congelados; no se optimiza a partir de estos casos.
- La exportación pública del 17 de diciembre incluye 65 de los 70 CSV inventariados (3.380 registros archivo-caso), con cinco artefactos excluidos. Se publican campos seleccionados, no las rutas completas del agente ni los logs brutos. La revisión de privacidad sigue siendo necesaria para futuras publicaciones. Snapshots brutos, credenciales y respaldos binarios permanecen en local.

## Tecnologías

Python · pandas · Google Cloud Dialogflow CX API · evidencia CSV · Git · diseño conversacional · QA lingüístico

_Última actualización documental: 27 de diciembre de 2026 (experimento 15)._
