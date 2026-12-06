# Flujo de generación de personajes

## Propósito

El sistema transforma una descripción libre del jugador en un personaje narrativamente reconocible y mecánicamente revisable. No genera personajes aleatorios ni optimiza las puntuaciones por encima de la identidad del concepto. No crea personajes de aventura hasta recibir sus conceptos.

## Arquitectura actual

| Capa | Responsabilidad |
| --- | --- |
| Skill `crear-personaje` y perfil Generador | Orquestar entrevista breve, interpretación, desarrollo, revisiones y estados. |
| Modelo JSON versionado | Conservar concepto, decisiones, mecánica, citas, campaña, públicos y dependencias. |
| Adaptador Cultos en `tools/characters.py` | Crear un registro vacío, validar límites aritméticos, calcular valores cubiertos, revisar grupos y generar Markdown de jugador mediante lista permitida. |
| `gameboard-rules-engine` | Recuperar evidencia oficial con el ámbito registrado. No modifica ni valida personajes. |
| Director, Preparador y Auditor | Fijar alcance, aportar la aventura y revisar la ficha y las entregas. |

La interpretación del lenguaje natural se realiza en la fase de trabajo del skill y queda escrita en el modelo; no se atribuye capacidad NLP a un comando determinista. El perfil especializado no sustituye al Arquitecto de integración narrativa: este último solo guía una integración causal de campaña cuando se solicita.

## Arqueología de reglas

Consulta completada con el CLI real del motor, en solo lectura. Ámbito: Hitos / `cultos-innombrables` / edición `unknown` / modo `rol` / sin expansiones. Fuente primaria `manual-es`, autoridad `oficial`, extracción SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`; original PDF declarado en el registro con SHA-256 `0ca069db72c486921327b78adcee3b55fa9aae509f43ca8a27cc695cdc96edc9`, pero no disponible en el motor local para cotejo visual. Revisión del motor observada: `19da680577965fb9f61a50b0169446d28b691d1f`; manifiesto `73871c9d785f86a6e6211723cccd6d1d60539ecac4fe17b376909d184a73dfbb`.

| Elemento | Evidencia oficial consultada (página física PDF) | Consecuencia de implementación |
| --- | --- | --- |
| Orden de creación | Manual, pp. 19–29 | Concepto; características; hitos; habilidades; cita; Drama; cálculos; complicación. |
| Concepto | p. 19 | Texto libre y aspecto central, conservado literalmente. |
| Características | p. 20 | Fortaleza, Reflejos, Voluntad e Intelecto; 20 puntos, cada una de 1 a 10, más un rasgo descriptivo. |
| Hitos | p. 21 | Cuatro frases biográficas. Hasta dos ocultos solo si el DJ lo permite; se eligen dos hitos visibles. |
| Habilidades | pp. 22–28 | 40 puntos; normalmente 7–12 habilidades, máximo recomendado 14; puntuación 1–10. Hay ocho categorías básicas: Forma física, Combate, Interacción, Percepción, Subterfugio, Cultura, Profesión y Ocultismo. Se recomienda cubrirlas; el DJ puede permitir una básica a 0 por trasfondo. Arcanas cuestan puntos de habilidad y son una capacidad adicional. |
| Cita, Drama y complicación | pp. 28–29 | Una cita, Drama inicial 5 (rango 1–10 con ajustes autorizados) y una complicación. |
| Valores derivados | p. 29; Resistencia comprobada además en p. 54 | El adaptador calcula Aguante, Resistencia, Defensa, Iniciativa, daño, Entereza, Estabilidad Mental y Degeneración; retiene los datos fuente usados. |
| Profesión, equipo y recursos | pp. 26–27 y 63 | Se ofrecen ejemplos de capacidades y acceso narrativo por profesión. El equipo se trata por sentido común y aspectos implícitos; no se halló un presupuesto independiente de compra inicial. El DJ lo resuelve según profesión y aventura, sin inventar una tabla. |
| Ventajas/desventajas y arquetipos | Creación, pp. 19–29 | No se selecciona una clase o arquetipo ni se usa un subsistema de compra separado: el concepto, rasgos, hitos, habilidades, cita y complicación cubren funciones afines. |
| Culto | p. 19 remite al capítulo VI, creación de cultos pp. 166–171 | La creación del culto es una decisión colectiva de campaña, separada del presupuesto individual; la hoja individual incluye un campo para su identificación. No se asigna automáticamente a personajes de una aventura. |
| Hoja | Hoja oficial, p. 284; hoja de culto, p. 285 | La ficha individual incluye nombre, concepto, cita, complicación, culto, cuatro características/rasgos, habilidades, hitos, habilidades arcanas, Drama, Degeneración, Salud/Resistencia, Cordura/Estabilidad Mental, Defensa, Iniciativa y daño/ataques. El motor conserva solo el texto de la página: no tiene el PDF original para medir el diseño ni verificar campos interactivos. |
| Magia y prerrequisitos | Inicio del capítulo VII, p. 186; adquisición p. 28 | Se pueden adquirir capacidades arcanas gastando puntos como en una habilidad. Los ejemplos no forman una lista cerrada y el DJ y el grupo pueden crear otras. Cada poder concreto necesita una consulta propia sobre efecto, coste y requisitos; esta implementación no los inventa ni certifica. |
| Erratas y discrepancias | Manifiesto y cotejo secundario de pantalla | No se encontró una fuente de erratas oficial en las capacidades consultadas. La pantalla es secundaria; los avisos sobre reglas discrepantes siguen la skill de consulta. |

La extracción pierde glifos de las categorías de habilidad, aunque las leyendas de texto identifican las ocho categorías. No está validada semánticamente en todas sus tablas y el original PDF no está disponible localmente para cotejo visual. Las citas de arriba usan página física PDF del motor. El hash íntegro prueba integridad de la extracción frente al manifiesto, no pertinencia de una cita concreta.

## Uso

```powershell
python -B tools/characters.py references
python -B tools/characters.py init --task <tarea> --id <personaje> --concept-file <concepto.txt>
python -B tools/characters.py validate <ruta-a-personaje.json> --report <informe-validacion.json>
python -B tools/characters.py party <personaje-a.json> <personaje-b.json>
python -B tools/characters.py player-md <personaje.json> --output <introduccion-jugador.md> --replace
python -B tools/characters.py gm-md <personaje.json> --output <dossier-privado-dj.md> --replace
python -B tools/characters.py player-pdf <personaje.json> --output <introduccion-jugador.pdf> --replace
python -B tools/characters.py player-docx <personaje.json> --output <introduccion-jugador.docx> --replace
python -B -m tools.characters sheet-pdf <personaje.json> --output <ficha-cultos.pdf>
```

`init` conserva la descripción byte a byte junto al JSON y crea un modelo en estado `concept_received`; no intenta adivinar mecánicas. El JSON es la fuente de verdad y separa solicitudes explícitas, interpretaciones y propuestas nuevas. `references` consulta el estado de solo lectura del motor en vivo y detiene la actualización si la huella o el hash del manual no están verificados. Las vistas se derivan de una lista de campos permitidos. El modelo solo está completo cuando incluye referencias del manual para cada sección mecánica y para cada habilidad.

`validate` comprueba forma, ámbito, presupuestos, las ocho categorías y las fórmulas consultadas; devuelve `valid_pending_game_master_review` cuando las comprobaciones locales pasan. Con `--report` registra el hash del JSON examinado, fecha y resultado. Incluye avisos de cobertura y revisión. Una salida sin errores no equivale a aprobación del DJ ni certificación de legalidad total. `party` resume categorías compartidas para discusión, no asigna funciones ni impone diversidad. Puede recibir `--adventure-requirements <lista.json>` con pares de habilidad/puntuación mínima; señala huecos para discusión, pero el DJ determina si son realmente requisitos o si la aventura admite otras soluciones. `player-md`, `player-pdf` y `player-docx` nunca incorporan `gm_only` ni hitos ocultos; `gm-md` marca el contenido como privado y preserva las referencias. Los escritores rehúsan sobreescribir un archivo salvo que se especifique `--replace`.

## Ciclo y revisión

El flujo registra los estados `concept_received`, `interpreted`, `clarification_pending`, `narrative_draft`, `mechanical_draft`, `validation_pending`, `gm_review`, `player_review`, `approved`, `documents_ready` y `ready_to_play`. Guardar una nueva revisión no sobrescribe el concepto inicial ni las decisiones aprobadas. La integración con aventura/campaña enlaza identificadores y citas; no duplica el registro canónico ni escribe automáticamente en Metamundo.

Antes de una entrega a jugadores, inspecciona el texto, nombres, enlaces, metadatos y todo el contenido exportado. `player-md` excluye campos `gm_only`, pero la lista permitida no detecta hechos reservados copiados manualmente a campos públicos. La exportación final requiere la revisión de `exportar-jugadores`.

## Documentos y formatos

`sheet-pdf` rellena la ficha oficial editable de Nosolorol y conserva su diseño. Añade un anexo cuando el contenido no cabe. Consulta el análisis y las instrucciones de regeneración en la tarea `generador-personajes`.

## Requisito separado del motor

El motor actual expone estado, inspección de fuentes, búsqueda y lectura; el adaptador local confirma que no expone reglas de creación estructuradas, calculador de derivadas ni operación de validación de fichas. Para una certificación automatizada, el repositorio externo necesita una tarea independiente que publique un contrato de solo lectura para el perfil `cultos-innombrables` (edición unknown): reglas y prerrequisitos estructurados con páginas/hash, cálculo puro versionado de derivadas, validación de una ficha JSON y diagnósticos trazables. La aceptación debe cubrir valores límite, presupuestos, arcana/Degeneración, integridad de fuentes y discrepancias conocidas. Esa tarea debe resolverse y aprobarse en `gameboard-rules-engine`; este proyecto no modifica esa dependencia ni duplica su corpus.

## Ejemplos de invocación

- «Crea un personaje desde este concepto y conserva mi descripción original».
- «Quiero que sea médico forense, brillante y escéptico, pero incómodo al tratar con otras personas».
- «Busca una distribución no combatiente que siga representando el concepto; explícame solo las decisiones importantes».
- «Comprueba los cálculos de esta ficha y dime qué requiere aprobación del DJ».
- «Compara estos personajes en relación con la aventura sin cambiar sus conceptos».
- «Prepara el dossier privado del DJ y una introducción breve solo para el jugador».
- «Regenera las vistas de esta ficha después de que el jugador aprobara estos cambios».
