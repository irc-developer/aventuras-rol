# Recuperación del culto y su metatrama

**Estado:** recuperación documental amplia; integración canónica pendiente de elección de versión y confirmación de continuidad.  
**Ámbito solicitado:** Hitos / `cultos-innombrables` / edición `unknown` / modo `rol` / sin expansiones.  
**Ruta de tarea:** `sistemas/cultos-innombrables/tareas/recuperacion-culto-empresa-influencers/`.

## Resultado de búsqueda

No apareció un MCP conectado para `gameboard-rules-engine`. El inventario MCP del entorno mostró recursos de `warhammerwiki` (ajenos a este juego) y de `codex_apps`; no los usé para recuperar reglas de Cultos. El repositorio local del motor sí está configurado y responde mediante `tools/rpg.py`; sus operaciones consultadas fueron de solo lectura. El ámbito del motor declara manual español, edición desconocida, modo rol y ninguna expansión.

La recuperación creativa procede de dos lugares distintos:

1. Una conversación de ChatGPT titulada **Culto en Empresa Influencers**, iniciada el 1 de septiembre de 2023 y actualizada el 3 de septiembre de 2023. Se conserva la conversación obtenida con `read_thread` en [`archivo/conversaciones/Culto-en-Empresa-Influencers.json`](archivo/conversaciones/Culto-en-Empresa-Influencers.json). La conversación incluye la introducción escrita por Iván y dos correcciones explícitas de identidad.
2. El repositorio local `rol-markdown`, revisión `c2220de60de9824ba4cd11cba07edc6d53e5730a`, fechada el 10 de agosto de 2026. Se archivó íntegra la carpeta `modules/coro-ultima-escena/` y diez archivos enlazados del módulo de *Habitación 311*, incluidos los escenarios a los que apunta su metatrama. El repositorio estaba limpio en la comprobación; los archivos de origen no se modificaron. El checkout externo `gameboard-rules-engine` ya mostraba cambios y archivos sin seguimiento al inspeccionarlo; no se le escribió ni se intentó limpiar o revertirlos.

El dossier más reciente llama a la facción **El Coro de la Última Escena** y a su líder **Mara Vesper**, pero sus metadatos y su texto la clasifican como `gm-suggestion`, estado `reviewed`, confianza media. La adaptación de *Habitación 311* también es `gm-suggestion`; el documento de canon de mesa declara que no hay sesiones. Por ello, la fecha más reciente no demuestra aprobación.

## Repositorios, instrucciones y perfiles aplicables

- En `aventuras-rol`, `.github/` no existe. Se leyeron `AGENTS.md`, `README.md`, el modelo del Metamundo y el flujo de recuperación. El catálogo del sistema solo contiene la aventura publicada *Una noche en el hotel Álvarez-Honesto*; el universo conserva `canon-vacio-hasta-confirmacion` y la campaña aún no fija culto ni continuidad.
- En el repositorio fuente `rol-markdown`, se leyeron `AGENTS.md`, `.github/instructions/provenance.instructions.md` y las instrucciones de ámbito Hitos. De allí se aplicó la distinción entre `canon`, `derived`, `gm-suggestion` y `table-canon`, sin adoptar sus reglas de ingestión de PDF para este traslado.
- Perfiles locales usados como guía: **Director**, **Guardián y cronista del Metamundo** y **Auditor**. Son perfiles documentados, no agentes ejecutables.
- Skills locales de `aventuras-rol` usadas: `titula-temas`, `proponer-metamundo`, `continuidad`, `consultar-reglas` y `validar-calidad`. Del archivo de origen se consultaron `analyze-campaign-structure` y `update-campaign-state`; esta última confirma que una propuesta no sustituye notas de sesión.
- No se delegó trabajo: la tarea es una recuperación trazable en un único espacio de escritura y las instrucciones no exigen agentes en paralelo.

## Material encontrado e inventariado

| Fuente | Hallazgo | Autoridad y estado | Conservación |
|---|---|---|---|
| Conversación de 2023, «Culto en Empresa Influencers» | Selene Narrow, alias GlamourWave, GlamourSphere, difusión de la desesperación, objetivo de destrucción mundial, compra/recogida del Sillón del Diablo y corrección de nombre | Texto creativo de Iván; propuesta para una partida, sin notas que acrediten que se jugó | Transcripción JSON completa en `archivo/conversaciones/`; el manifiesto registra el SHA-256 local |
| `rol-markdown/modules/coro-ultima-escena/` | Ficha del Coro, Liminalia, Mara, Audiencia del Telón, estructura, símbolos, ganchos, cifras de culto y PNJ | `gm-suggestion`; revisado editorialmente, no aprobado como campaña | Once archivos copiados byte a byte; hashes de origen y copia en `manifiesto-recuperacion.json` |
| Adaptación de `habitacion-311` | Propuesta de que los PJ sean célula del Coro y estudien 311 como ruptura | `gm-suggestion`; el manifiesto de aventura mantiene sistema/edición/source_set desconocidos | Diez archivos relevantes archivados; el PDF de *Habitación 311* no está presente para cotejo |
| Aventura publicada *Una noche en el hotel Álvarez-Honesto* | El Sillón del Diablo, Elvira Ramírez y la opción de que el culto encargue su recogida | Fuente publicada; cuatro páginas PDF locales, extracción con SHA registrado | Ya preservada en el repositorio destino; referencia y hashes en el manifiesto |
| Motor local `gameboard-rules-engine` | Extracción oficial paginada del manual y CLI de búsqueda/lectura | Dependencia externa de solo lectura; edición desconocida | No se copió ni modificó; se registran motor, extracción, autoridad y hashes |

No se encontraron imágenes o archivos visuales propios del culto. Sí consta una descripción textual del emblema y una referencia externa de inspiración para Mara, que queda como procedencia del archivo original, no como canon. No se encontró una propuesta explícitamente rechazada. La conversación de 2023 corrige que Selene y «Seraphina» no son dos personajes: el nombre pretendido tras la corrección es Selene Narrow; «Seraphina» queda como error de borrador, no alias.

## Reconstrucción histórica y autoridad creativa

### Versión de 2023 — concepto de empresa e influencer

El culto carece de nombre en la conversación recuperada. La figura central es **Selene Narrow**, conocida públicamente como **GlamourWave**, y creadora de **GlamourSphere**. La empresa persigue dinero para sostener sus negocios y una red de personas influyentes con la que extender la desesperación. El fin más extremo atribuido a Selene es la destrucción mundial mediante desesperación. Como plan de aventura, Selene compra —o espera comprar— el Sillón del Diablo porque busca conocimiento y envía a los PJ a recogerlo al hotel Álvarez-Honesto.

La introducción fue presentada por Iván como material para una partida con jugadores novatos. No se ha encontrado acta de aprobación de campaña ni nota de que la aventura llegara a jugarse. Las respuestas elogiosas del asistente no son evidencia de aprobación de Iván. La última corrección de Iván sí es evidencia explícita para la identidad de un solo personaje y la corrección del nombre.

### Versión de 2026 — El Coro de la Última Escena

El módulo posterior desarrolla una organización reutilizable: fachada empresarial **Liminalia Experiencias, S.L.**; culto **El Coro de la Última Escena**; líder **Mara Vesper**, «La Directora». Su ideología interpreta la identidad como una narración que puede desmoronarse en una «ruptura». Algunas personas del círculo creen oír a la **Audiencia del Telón**, cuya existencia se deja sin resolver. Mara quiere que ocurra una ruptura genuinamente imprevisible, aunque intenta controlar las condiciones.

El módulo propone estructura en anillos, reclutamiento selectivo, lema, saludo, iconografía, seis hitos, secretos, ganchos, debilidades y valores mecánicos. La sección de procedencia declara expresamente como `GM SUGGESTION` la empresa, el Coro, la Audiencia, Mara, valores, hitos y ganchos. El módulo declara que es material de DJ, no organización publicada.

### Vínculo de campaña con *Habitación 311*

Un archivo `gm-suggestion` propone enviar a una célula del Coro a Forestmouth para estudiar la habitación 311 y decidir qué hacer con un tomo, Ann-Marie y una semilla. Los desenlaces dependen de los jugadores. El módulo conserva el canon de mesa vacío y no registra sesión. La fuente PDF referenciada tiene hash `cabe248b351a3e3e49ab7127d519d8e7e2c08dfe52b03e4ed80c176a64341c79`, sistema/edición/source_set `unknown`, y no está disponible en `rol-markdown`; esa aventura no se ha cotejado aquí.

### Conclusión histórica

El archivo de 2026 es la versión escrita más reciente, pero no la última versión aprobada identificable. No hay constancia de una aprobación explícita para ninguna de las dos organizaciones como canon de la campaña. El cambio de Selene/GlamourSphere/desesperación global a Mara/Liminalia/rupturas podría ser una revisión, una alternativa o una facción distinta; ninguna fuente establece cuál. Se mantienen ambas versiones separadas y pendientes de decisión, sin fusionar nombres, historias ni objetivos.

## Relación con el Metamundo actual

El estado local actual sigue siendo: universo `principal` con canon inicial vacío hasta confirmación; campaña `principal` sin culto, PJ ni continuidad confirmados; cero sesiones registradas. La recuperación no afirma que Selene, Mara, Liminalia, el Coro, la Audiencia ni la relación con 311 existan en esa continuidad. Se dejó preparada una propuesta del Metamundo sin aprobar en `universos/principal/campanas/principal/proposals/recuperacion-culto-empresa-influencers.json`; `world propose` la registra como `proposed`, `requires_approval: true`, `applied: false`.

El objeto sí pertenece al material publicado de *Una noche en el hotel Álvarez-Honesto*: la fuente presenta el Sillón del Diablo como artefacto con conocimiento y costes, e indica que el culto puede encargar a los PJ ir a recogerlo (Rol Gratis Volumen 1, pp. 20–23; fragmento local de 4 páginas, SHA-256 del original `c55841dd79d269df3cf8f94f9fdf03b59249f82c3ccea2e247526eff17fc099e`). Que lo compre Selene, que los PJ lo recuperen o que sus efectos ocurran en esta campaña sigue sin confirmar.

## Alcance no verificable

- La interfaz MCP del motor de reglas no está conectada en este entorno. Se usó su CLI local real, con evidencia oficial y hashes coincidentes.
- El PDF original de *Cultos Innombrables* no está disponible dentro del motor; la consulta utilizó su extracción paginada, cuyo hash coincide con el manifiesto.
- No hay búsqueda MCP por contenido completo de todas las conversaciones históricas. Se revisó el historial de títulos/resúmenes accesible y se leyó íntegramente la conversación que coincide con el culto; pueden existir chats antiguos titulados de otra forma.
- El PDF de *Habitación 311* no está disponible en el archivo fuente; sus adaptaciones se conservan como propuestas y sus hechos publicados no se revalidan.
- No consta un registro de imágenes. El archivo de origen no contiene recursos visuales del culto.

## Entregables relacionados

- [Dossier consolidado pendiente](DOSSIER-PENDIENTE.md)
- [Mapa de relaciones](MAPA-RELACIONES.md)
- [Cronología](CRONOLOGIA.md)
- [Secretos y misterios](SECRETOS-Y-MISTERIOS.md)
- [Metatrama y hilos activos](METATRAMA-PENDIENTE.md)
- [Oportunidades creativas](OPORTUNIDADES.md)
- [Contradicciones y decisiones pendientes](PENDIENTES.md)
- [Validación mecánica](VALIDACION-MECANICA.md)
- [Manifiesto de recuperación](manifiesto-recuperacion.json)

## Auditoría final

La recuperación documental identificada se archivó con trazabilidad; los dos cuerpos creativos no se mezclaron y ninguna sugerencia pasó a hecho de campaña. La propuesta queda sin aprobar y el Metamundo canónico no se alteró. Las áreas que no pudieron verificarse constan arriba. La recuperación no puede certificarse exhaustiva respecto a chats con títulos no relacionados o a una historia de aprobaciones ausente en las fuentes accesibles.
