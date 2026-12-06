# Arquitectura y plan de desarrollo de aventuras de rol

Propuesta para Iván. Versión 1, 5 de diciembre de 2026. Estado: pendiente de decisiones de diseño e implementación.

La recomendación es construir un espacio local de preparación basado en Markdown, con fuentes originales inmutables, cambios narrativos revisables y un Metamundo que crezca a partir de las partidas. `gameboard-rules-engine` aportará evidencia mecánica mediante su interfaz real de línea de comandos. `aventuras-rol` conservará la autoridad sobre la preparación narrativa; Iván decidirá las adaptaciones y el canon de su campaña.

El primer producto utilizable debe permitir incorporar un PDF aportado por Iván, comprender la aventura, revisar sus puntos débiles, consultar las reglas pertinentes y producir un paquete de sesión. Debe incluir desde el principio referencias, separación entre DJ y jugadores y un registro mínimo de lo ocurrido. La generación visual y el Metamundo avanzado se incorporarán después de comprobar ese recorrido completo.

En la fase de investigación este documento fue la propuesta completa. En respuesta a la instrucción posterior de implementar el desarrollo completo, la estructura, herramientas y piloto descritos al final se materializaron en el repositorio. La aventura real de cuatro páginas aportada después se incorporó, se analizó y se preparó en el alcance revisable que Iván autorizó.

## 1 Evaluación del ecosistema existente

### Repositorio de destino e instrucciones

`aventuras-rol` contiene únicamente `.git`; la rama `main` todavía no tiene commits. No hay `.github`, `AGENTS.md`, código, plantillas ni instrucciones propias que reutilizar. Se aplican las preferencias facilitadas por Iván: comunicación en español, uso natural de su nombre y título breve del chat mediante el skill `titula-temas`.

En `gameboard-rules-engine` se han leído `AGENTS.md`, el flujo de `.github/workflows/tests.yml`, la documentación de arquitectura y recuperación, los tres skills locales y las instrucciones específicas de Cultos. Sus instrucciones se aplican al trabajo dentro de ese repositorio; no deben copiarse indiscriminadamente al nuevo proyecto. En particular, su política de eliminar PDF tras una extracción validada es incompatible con el requisito de conservar los originales de las aventuras y no se trasladará.

### Capacidades reales del motor

| Área | Hallazgo comprobado | Implicación para aventuras de rol |
| --- | --- | --- |
| Arquitectura | Paquete Python `gameboard_rules`, versión declarada 0.1.0; Python 3.10 o posterior; dependencia principal `jsonschema`. | Integración local ligera. |
| Interfaz | CLI `gameboard`, equivalente a `python -m gameboard_rules`, con salida JSON. | Usar el contrato de CLI antes que acoplarse a funciones internas. |
| Catálogo | 25 juegos registrados; Cultos Innombrables es el único de la categoría `rol`. Los demás son juegos de mesa. | El motor es multi-juego, pero no se ha demostrado soporte de otros juegos de rol. |
| Reglas | Descubrimiento, estado, inspección de fuentes, búsqueda y lectura paginada. | Recuperación de evidencia; la interpretación y evaluación de una propuesta corresponden al agente. |
| Búsqueda | SQLite/FTS5 derivado, filtros de juego, edición, modalidad, expansión y tipo de fuente; límites de resultados. | Reutilizar ese índice sin duplicarlo en aventuras. |
| Integridad | Hashes, procedencia, localizadores y detección de fuentes cambiadas respecto al índice. | Guardar la evidencia usada y revisar su vigencia. |
| Recuperación | Reformulación, glosario, inspección, lectura directa y diagnóstico antes de declarar una laguna. | Un resultado vacío o un fallo operativo no autorizan inventar una regla. |
| Recursos | Proveedor de ayudas de Everdell; herramientas específicas para guiones de Blood on the Clocktower. | No hay generador de ayudas ni validador automático de encuentros de Cultos. |
| Infraestructura | No utiliza MCP propio, embeddings, base vectorial ni servicio persistente. | No introducir esas capas para esta integración. |
| Automatización | GitHub Actions instala extras de PDF y pruebas, reconstruye el índice y ejecuta pytest con Python 3.10 y 3.14. | Es una configuración existente, no una prueba ejecutada en esta planificación. |
| Agentes y skills | Tres skills en `.agents/skills`: consulta, mantenimiento y Blood on the Clocktower; sin perfiles de agentes encontrados en `.agents`. | Reutilizar el procedimiento de consulta; no presuponer una plantilla de agentes disponible. |

Fuentes principales: [instrucciones del motor](../gameboard-rules-engine/AGENTS.md), [descripción general](../gameboard-rules-engine/README.md), [arquitectura](../gameboard-rules-engine/docs/architecture/engine.md), [recuperación](../gameboard-rules-engine/docs/architecture/recovery.md), [CLI](../gameboard-rules-engine/src/gameboard_rules/cli.py), [búsqueda](../gameboard-rules-engine/src/gameboard_rules/index.py) y [lectura directa](../gameboard-rules-engine/src/gameboard_rules/sources.py).

### Cultos Innombrables disponible

El ámbito registrado es `game=cultos-innombrables`, `edition=unknown`, `mode=rol`, sistema Hitos y conjunto `hitos-cultos-innombrables`. No hay expansiones registradas. El rango de jugadores es desconocido; `players: null` no significa ilimitado. La pertenencia a Hitos no permite incorporar reglas de otras versiones de Hitos.

El manual tiene 292 páginas físicas conservadas en JSON con texto y coordenadas. Se conservan además transcripciones y una síntesis, ambas elaboradas. La Pantalla del DJ aporta ocho páginas, una transcripción de 11 tablas o leyendas con 71 filas y un cotejo elaborado de discrepancias. Las seis fuentes registradas están disponibles y sus hashes coinciden con el manifiesto.

El manual es la fuente mecánica primaria. La pantalla es secundaria y el cotejo no es una fe de erratas oficial. Hay discrepancias de iniciativa y resúmenes de salud o estados mentales, una inconsistencia interna sobre uso mayor de magia, una anomalía compartida de daño de Petardo y un límite mental ambiguo. Algunos glifos del manual faltan y no todas las tablas o formularios tienen validación semántica. El diseño debe conservar estos límites, incluidos los bloqueos que afecten a una consulta concreta.

Los PDF originales no están dentro del motor. Su documentación señala un archivo de procedencia, pero no se ha inspeccionado ese otro repositorio ni se necesita para las consultas textuales probadas. Si una nueva consulta exige cotejo visual, habrá que localizar el original autorizado y comprobar su hash antes de utilizarlo.

Fuentes: [ámbito e instrucciones de Cultos](../gameboard-rules-engine/knowledge/games/rol/cultos-innombrables/AGENTS.md), [cobertura](../gameboard-rules-engine/knowledge/games/rol/cultos-innombrables/README.md), [manifiesto](../gameboard-rules-engine/knowledge/games/rol/cultos-innombrables/juego.json) y [pantalla y discrepancias](../gameboard-rules-engine/knowledge/games/rol/cultos-innombrables/PANTALLA.md).

### Comprobaciones de consulta

Se ejecutaron desde `aventuras-rol`, usando Python 3.14, `PYTHONPATH` temporal hacia `src` y `-B` para evitar bytecode en la dependencia:

| Comprobación | Resultado observado |
| --- | --- |
| `games list` | 25 juegos, sin errores de manifiesto. |
| `doctor --format json` | Estado `ok`, índice disponible, fuentes presentes; no se solicitó aquí hash global de todo el catálogo. |
| `games status --game cultos-innombrables --edition unknown --mode rol --check-hashes` | Estado `available`; seis fuentes disponibles, seis coincidencias de hash. |
| `aids list` | Solo el proveedor `everdell-turn`. |
| Búsqueda de puntos dramáticos con límite 2 | Evidencia del manual en páginas PDF 28 y 46, con hashes verificados. |
| Lectura de `manual-es`, página PDF 41, límite 1500 | Lectura correcta; `next_offset=1500`, por lo que el fragmento no representa la página completa. |

La primera captura de algunas salidas tuvo un fallo de decodificación de consola de Windows. La repetición con UTF-8 explícito funcionó. La integración deberá fijar la codificación de entrada y salida, sin depender de la página de códigos de la terminal.

La dependencia tiene cambios previos sin confirmar y archivos de Cultos todavía sin seguimiento en Git. La revisión de `HEAD` es `23e83815432384c53e9ed2e85d5fb0369061836c`, pero ese commit por sí solo no reproduce el estado inspeccionado. Un registro de integración deberá guardar también hashes del manifiesto, fuentes y código relevante. No se han confirmado ni alterado esos cambios.

### Skills aplicados y evaluados

Se aplica `titula-temas` al chat y `pages:write-page` a la organización editorial del informe local, respetando que el destino solicitado es este proyecto y que no se publicará nada. Se ha leído el skill local de consulta del motor y se ha seguido su procedimiento de recuperación acotada. Los skills de PDF, documentos e imágenes se han examinado para evaluar herramientas y requisitos futuros; no se han generado archivos de esos tipos. No procede usar ahora skills de creación de skills, sitios, Warhammer, presentaciones, hojas de cálculo ni mascotas.

## 2 Arquitectura propuesta y decisiones principales

El repositorio será una biblioteca de trabajo del DJ con pequeñas herramientas de validación y recuperación. Los archivos legibles serán la base persistente; la conversación servirá para trabajar sobre ellos. No habrá una aplicación web, servidor de agentes ni base de datos canónica en el MVP.

Se distinguen cuatro responsabilidades de información:

1. **Fuentes:** qué dice una publicación o qué aportó Iván, con versión y localizador.
2. **Preparación:** interpretaciones, propuestas y adaptaciones para jugar una aventura.
3. **Metamundo:** entidades y afirmaciones del universo compartido, con alcance de campaña y estado editorial.
4. **Mesa:** qué se preparó, qué se jugó y qué consecuencias se confirmaron.

El motor mantiene la autoridad documental de reglas. El repositorio narrativo puede conservar referencias y evidencia acotada necesaria para justificar una decisión, pero no otro manual, índice o corpus mecánico. Una regla casera aprobada se registra como excepción de la campaña, manteniendo visible la regla oficial de la que se aparta.

Los sistemas, universos y campañas tendrán identificadores diferentes. Un sistema puede tener varios universos; un universo, varias campañas o ramas independientes. La primera campaña de Cultos usará un único universo y una única rama activa. Esto ofrece continuidad desde el inicio sin construir un motor general de universos alternativos.

```mermaid
flowchart LR
    I[Iván] --> D[Director de preparación]
    P[PDF original inmutable] --> F[Fuentes y extracción paginada]
    F --> A[Análisis y preparación]
    D --> A
    R[Motor de reglas en solo lectura] --> E[Evidencia mecánica]
    E --> A
    M[Metamundo de la campaña] --> A
    A --> C[Cambios propuestos]
    C --> V[Revisión de calidad]
    V --> AP[Aprobación de Iván cuando corresponda]
    AP --> S[Preparación de sesión]
    S --> J[Paquete para jugadores revisado]
    S --> N[Notas de partida]
    N --> H[Crónica y propuestas de actualización]
    H --> AP
    AP --> M
```

El diagrama representa flujos de información. Aprobar preparación o una crónica no aplica por sí solo todos los cambios al Metamundo: cada aprobación debe identificar su alcance.

## 3 Organización y formatos del repositorio

El siguiente árbol describe el estado objetivo. Se crearán únicamente las carpetas necesarias para cada fase; no se sembrará todo vacío.

```text
aventuras-rol/
  README.md
  AGENTS.md
  .github/
    instructions/                  Instrucciones adicionales solo si se necesitan
    workflows/                     Validaciones locales trasladables a CI
  .agents/
    skills/<skill>/SKILL.md
    roles/                         Especificaciones de los perfiles propuestos
  docs/
    arquitectura/
    decisiones/                    Decisiones y cambios de contrato
    flujos/
    validacion/
  configuracion/
    integraciones.ejemplo.json      Sin rutas privadas de una máquina
  plantillas/
    aventura.md
    escena.md
    entidad.md
    afirmacion.md
    cambio.md
    sesion.md
    cronica.md
    recurso.md
  esquemas/                        Contratos pequeños de metadatos y JSON
  herramientas/                    Consulta auxiliar y validación propias
  pruebas/
    casos-sinteticos/               Sin textos comerciales
  sistemas/
    cultos-innombrables/
      sistema.md                   Identidad y enlace al ámbito del motor
      perfil-preparacion.md        Tono y criterios específicos del juego
      fuentes/
        catalogo.json               Fuentes narrativas y sus versiones
        originales/<fuente>/<version>/original.pdf
        extracciones/<fuente>/<version>/paginas.json
        extracciones/<fuente>/<version>/estructura.json
        revisiones/                Cobertura, OCR y problemas documentados
      recursos/
        registro/                  Fichas de activos del sistema
        identidad-visual/
        archivos/<sha256>/         Binarios compartidos, una sola copia
      universos/
        <universo>/
          universo.md
          ambientacion/            Hechos publicados con referencia
          entidades/<tipo>/<id>.md
          afirmaciones/<id>.md
          hilos/<id>.md
          campanas/
            <campana>/
              campana.md           DJ, rama, personajes, límites y reloj
              estado.md            Resumen derivado de hechos vigentes
              afirmaciones/<id>.md Adaptaciones, hechos y creencias de esta mesa
              decisiones/<id>.md
              propuestas/<id>.md
              cronologia.md        Vista derivada con enlaces a registros
              aventuras/<instancia>/
                aventura.md        Referencia a la edición de la aventura
                analisis.md
                escenas/<id>.md
                investigacion.json
                mecanicas.md
                cambios/<id>.md
                recursos/<id>.md   Referencias a activos y usos locales
                sesiones/<id>/
                  preparacion.md
                  mesa.md
                  recursos.md
                  notas-originales.md
                  cronica.md
                  propuestas-metamundo.md
                control/           Revisiones y estado de preparación
      aventuras/
        <aventura>/<version>/
          ficha.md                 Definición editorial reutilizable
          fuente.md                Localizador del PDF y extracción
          original-derivado/       Escenas y entidades extraídas con citas
          analisis-base.md
  exportaciones/
    dj/<campana>/<sesion>/
    jugadores/<lote>/               Solo archivos aprobados para entregar
  .local/                          Rutas de la máquina y contexto activo
  .cache/                          Índices y vistas regenerables
  tmp/                             Trabajo temporal
```

`roles/` es una especificación documental, no un formato ejecutable de agentes que se presuponga compatible con Codex. En implementación se comprobará qué mecanismo admite el entorno. Los identificadores y nombres de carpeta serán estables y aptos para Windows; los títulos visibles y documentos estarán en español.

### Markdown y Obsidian

Se recomienda Markdown UTF-8 con propiedades YAML planas para notas, fichas y registros. Los grafos de pistas, extracciones y manifiestos estructurados pueden usar JSON. Una ficha narrativa debe seguir siendo comprensible sin ejecutar herramientas. Las relaciones complejas no se introducirán como grandes objetos anidados en el panel de propiedades de Obsidian: su documentación señala que esas propiedades requieren el modo fuente. [Propiedades de Obsidian](https://obsidian.md/help/properties).

Obsidian será un visor opcional. Se preferirán enlaces Markdown con destino explícito e identificadores estables, evitando depender de complementos, consultas Dataview, bloques exclusivos o un grafo visual para comprender las relaciones. Obsidian admite tanto enlaces Markdown como wikienlaces y ofrece desactivar estos últimos cuando interesa la interoperabilidad. [Enlaces internos de Obsidian](https://obsidian.md/help/links).

Las notas llevarán metadatos mínimos, ampliados solo por su tipo: `id`, `tipo`, `sistema`, `universo`, `campana`, `estado_editorial`, `visibilidad`, `fuentes` y `revision`. Un catálogo derivado resolverá ID a ruta. Renombrar una nota no cambiará su ID. La automatización deberá distinguir las rutas relativas al archivo de las rutas relativas a la bóveda de Obsidian y comprobar los enlaces en el visor elegido.

La definición editorial de una aventura será reutilizable. Cada preparación de campaña tendrá su propia instancia, referencias y modificaciones. Jugar dos veces la misma aventura no mezclará decisiones, pistas ni PNJ de ambas mesas. Un PNJ local permanecerá en la instancia; si se vuelve recurrente, se promoverá a entidad del Metamundo conservando el ID y un único lugar de definición.

## 4 Integración con gameboard rules engine

### Opción recomendada

Una pasarela local pequeña, futura y propia de `aventuras-rol` invocará únicamente comandos de consulta permitidos. No es una API ya existente ni requiere cambios en el motor. Su configuración resolverá la ruta del motor y el intérprete desde un archivo local ignorado por Git o parámetros explícitos, sin depender del directorio de trabajo.

La CLI declarada no está instalada como comando `gameboard` en el entorno inspeccionado. Sí funciona el módulo al establecer temporalmente `PYTHONPATH=<motor>/src`. El MVP puede usar ese mecanismo con un intérprete que disponga de las dependencias, sin instalar nada dentro de la dependencia. Se fijará UTF-8 para el proceso y se pasarán argumentos como lista, sin construir comandos de shell con textos del PDF.

Ejemplo equivalente a la consulta comprobada; es una instrucción de uso de la interfaz existente, no código de integración implementado:

```powershell
$env:PYTHONPATH = '<ruta-del-motor>/src'
$env:PYTHONIOENCODING = 'utf-8'
python -B -m gameboard_rules --root '<ruta-del-motor>' rules search `
  --game cultos-innombrables --edition unknown --mode rol `
  --limit 4 'puntos dramáticos'
```

Se permitirán `games list`, `games status`, `sources inspect`, `rules search`, `sources read`, `doctor` y, para descubrir capacidad, `aids list`. Se excluirán de esta pasarela `index rebuild`, migraciones, importaciones, exportaciones y generación de ayudas. `sources render` escribe un archivo y actualmente no dispone aquí de los PDF originales de Cultos; cualquier uso futuro será una acción separada con destino dentro de aventuras y un original verificado.

### Contrato de consulta y respuesta

| Elemento | Contenido que conservará la pasarela |
| --- | --- |
| Solicitud | Juego, edición, modalidad, expansiones explícitas, pregunta, escena o encuentro afectado y límite de salida. |
| Entorno | Ruta resuelta, versión del paquete, revisión Git informativa, hashes de manifiesto y del código usado; indicación de árbol con cambios. |
| Evidencia | `source_id`, autoridad, título, idioma, versión, página física o sección, hash de extracción, hash del original si existe, texto acotado y estrategia de búsqueda. |
| Integridad | `citation_verified`, `integrity_warning`, coincidencia del manifiesto y existencia real de hashes. |
| Aplicabilidad | Ámbito solicitado y segmentos aplicables. El texto devuelto por `sources read` puede incluir contenido fuera de esos segmentos; hay que verificarlo. |
| Resultado narrativo | Regla aplicable, interpretación, conflicto o laguna; efecto sobre la escena y alternativas para Iván. |
| Vigencia | Fecha de consulta y dependencias que invalidan la revisión si cambian. |

La pasarela verificará los selectores contra el manifiesto antes de buscar. `rules search` no realiza exactamente las mismas comprobaciones de identidad que `games status`; no conviene considerar la ausencia de error como validación de una edición. `sources read` entrega texto completo de página o fuente y metadatos de aplicabilidad; no es un recorte automático al ámbito narrativo solicitado.

Los estados de la pasarela distinguirán `evidencia_suficiente`, `evidencia_insuficiente`, `conflicto_de_fuentes` y `fallo_operativo`. Un código cero con `evidence_insufficient` no es una respuesta mecánica. Un indicador de cita verificada acredita integridad, no pertinencia ni corrección semántica. Una versión literal `"None"`, observada en la búsqueda, se conservará en la salida bruta y se normalizará como desconocida en la presentación.

### Validación mecánica

El consultor descompondrá el encuentro en decisiones: pruebas, dificultades, oposición, reservas, daño, terror, magia, equipo y excepciones pertinentes. Recuperará evidencia para cada punto importante, comprobará datos de los personajes disponibles y producirá un dictamen justificado. Los estados de revisión serán `compatible_con_evidencia`, `requiere_decision_dj`, `incompatible` o `no_evaluable`.

No se prometerá una puntuación matemática de equilibrio de encuentros de Cultos: no existe esa capacidad en el motor inspeccionado. La viabilidad incluirá advertencias prácticas sobre exposición, recursos y alternativas, diferenciando cálculo posible de juicio cualitativo. Las contradicciones internas de las fuentes permanecerán abiertas hasta que haya evidencia mejor o una resolución de mesa explícita.

La evidencia concreta podrá guardarse como recibo pequeño asociado a la escena. La lectura ordinaria volverá al motor; no se copiará el corpus. Si no está disponible, se podrá trabajar en narrativa y marcar pendientes mecánicos. Una escena no se presentará como validada a partir de memoria conversacional.

## 5 Catálogo de agentes propuestos

La propuesta inicial contempla cuatro perfiles lógicos, con activación selectiva. El uso normal comienza y termina con el Director. Las capacidades de investigación, horror, PNJ, reglas y recursos serán skills, no agentes permanentes. En el MVP bastan el Director y una pasada de Auditor; los otros perfiles se separarán cuando el tamaño de las fuentes o el riesgo de continuidad lo justifiquen.

**Actualización de arquitectura (ADR 007):** el trabajo posterior añadió el perfil documental `arquitecto-integracion-narrativa`, coordinado por el Director. Es una responsabilidad transversal de descubrimiento y deliberación que las skills de enlace existentes no cubrían; no convierte cada especialidad en un perfil ni se instala como agente ejecutable.

Las escrituras finales tendrán un único responsable: el Director. Los demás perfiles entregarán borradores y hallazgos en un área de trabajo de la tarea; no editarán simultáneamente el canon. Cada ejecución recibirá un paquete de contexto acotado y una lista explícita de rutas de lectura y escritura. Las restricciones documentales se acompañarán de permisos del entorno cuando este los permita; un nombre de rol por sí solo no garantiza aislamiento.

### Director de preparación

| Campo | Especificación |
| --- | --- |
| Propósito | Convertir peticiones naturales de Iván en resultados completos y persistentes. |
| Responsabilidades | Resolver contexto activo, seleccionar skills, coordinar etapas, presentar decisiones, aplicar cambios autorizados y actualizar el punto de reanudación. |
| Límites | No decide por los jugadores; no convierte propuestas en canon ni fabrica reglas. No modifica la dependencia de reglas. |
| Entradas | Petición, contexto de sistema y campaña, estado de aventura, límites creativos y aprobaciones vigentes. |
| Salidas | Entregable solicitado, registro de cambios, decisiones pendientes y siguiente paso concreto. |
| Contexto requerido | Instrucciones raíz, ficha activa, estado resumido, índices de fuentes y solo las entidades relevantes. |
| Skills | Todos los necesarios del catálogo, seleccionados por etapa; nunca cargados a la vez. |
| Herramientas | Archivos locales, búsqueda, herramientas de validación; CLI del motor en consulta; generación o web cuando la petición lo justifique. |
| Permisos | Lectura del proyecto; escritura solo en el alcance de la tarea. Canon e historia consolidada únicamente mediante aprobación trazable; motor en lectura. |
| Dependencias | Contexto activo, contratos y resultados de las etapas. |
| Invocación | Cualquier solicitud de trabajo. |
| Aprobaciones | Adaptaciones significativas, reglas caseras y aplicación de cambios persistentes de campaña; una autorización precisa ya concedida se reutiliza. |
| Fallos | Conserva lo completado, explica el bloqueo específico y continúa trabajo independiente; no registra una etapa fallida como terminada. |
| Validación | Resultado satisface la petición, referencias resueltas, estados correctos y sin escrituras fuera del alcance. |

### Preparador de aventuras

| Campo | Especificación |
| --- | --- |
| Propósito | Comprender una fuente extensa y desarrollar material jugable. |
| Responsabilidades | Ingesta interpretativa, análisis, estructura de pistas, mejoras justificadas, escenas, PNJ y especificaciones de recursos. |
| Límites | No aplica canon, no altera fuentes, no determina que algo ocurrió en partida y no publica recursos. |
| Entradas | Fuente versionada, objetivo de preparación, perfil del sistema y restricciones de campaña. |
| Salidas | Análisis con citas, borradores de escenas, propuestas de cambios y necesidades de recursos. |
| Contexto requerido | Extractos relevantes con páginas, mapa de escenas y subconjunto del Metamundo proporcionado por el Director. |
| Skills | S01 a S09, S12 a S14 y S17 a S20 según necesidad. |
| Herramientas | Lectura y búsqueda, inspección visual de páginas, CLI de reglas en consulta; web o generación solo dentro del encargo. |
| Permisos | Lectura de entradas; escritura de borradores y artefactos de trabajo asignados, sin acceso de escritura al canon. |
| Dependencias | Fuente legible; evidencia mecánica o pendientes documentados. |
| Invocación | PDF largo, análisis complejo, desarrollo de varias escenas o necesidad de aislar contexto de fuentes. En tareas pequeñas el Director usa los mismos skills directamente. |
| Aprobaciones | Propone cambios; las decisiones significativas se elevan a Iván mediante el Director antes de integrarlas. |
| Fallos | Identifica páginas o dependencias incompletas, entrega resultados parciales localizados y evita completar lagunas como si fueran originales. |
| Validación | Fidelidad de citas, alternativas jugables, carga de preparación proporcionada y separación entre fuente e invención. |

### Guardián y cronista del Metamundo

| Campo | Especificación |
| --- | --- |
| Propósito | Mantener continuidad entre aventuras y preservar lo ocurrido. |
| Responsabilidades | Recuperar hechos vigentes, revisar cronología, distinguir verdad de creencias, interpretar notas y proponer actualizaciones. |
| Límites | No realiza cambios canónicos por iniciativa propia, no resuelve ambigüedades de mesa por conveniencia y no convierte el plan en crónica. |
| Entradas | Notas originales, crónica, registros de entidades, rama activa y cambios candidatos. |
| Salidas | Diferencial propuesto, conflictos, dependencias afectadas, crónica borrador y material que debe revisarse. |
| Contexto requerido | Sesión actual, hechos afectados, relaciones cercanas y eventos anteriores pertinentes; no toda la campaña. |
| Skills | S10, S11, S15, S16, S22 y S23. |
| Herramientas | Archivos, búsqueda por ID, validador de fechas y relaciones. Consulta al motor si un cambio depende de una regla. |
| Permisos | Lectura del alcance de campaña; escritura de propuestas de actualización y borradores. La aplicación final corresponde al Director. |
| Dependencias | Identificadores estables, procedencia y estado editorial de los registros. |
| Invocación | Después de una sesión, al vincular aventuras o ante un cambio que afecte varias entidades o momentos. |
| Aprobaciones | El lote de modificaciones de canon e historia consolidada necesita aprobación exacta; registrar notas brutas no la necesita. |
| Fallos | Retiene versiones previas, marca dudas y solicita solo la precisión que cambie el registro; hechos independientes pueden seguir avanzando. |
| Validación | Cada cambio tiene evidencia, alcance temporal, autoría y destino; ningún evento condicionado aparece como ocurrido sin confirmación. |

### Auditor de calidad

| Campo | Especificación |
| --- | --- |
| Propósito | Revisar el resultado con una tarea y criterios separados de su elaboración. |
| Responsabilidades | Referencias, reglas, continuidad, pistas, agencia, recursos, aprobaciones y protección de secretos. |
| Límites | No reescribe por preferencias personales, no aprueba en nombre de Iván y no sustituye evidencia faltante por confianza. |
| Entradas | Versión candidata, alcance de revisión, referencias decisivas y criterios de aceptación. |
| Salidas | Hallazgos priorizados con ubicación, efecto, evidencia y corrección concreta; dictamen para el alcance revisado. |
| Contexto requerido | Resultado y fuentes necesarias para contrastarlo; evitar cargar todo el razonamiento del autor para no arrastrar sus supuestos. |
| Skills | S02, S09, S11, S14, S19, S23 y S24. |
| Herramientas | Lectura, CLI del motor en consulta, validadores y previsualización visual de los formatos entregados. |
| Permisos | Solo lectura del candidato y sus fuentes; puede escribir el informe en una ruta asignada. |
| Dependencias | Candidato identificable por hash o revisión; resultados de verificaciones automáticas. |
| Invocación | Antes de declarar una aventura preparada, aplicar un lote de continuidad complejo o entregar material a jugadores. Para una corrección menor basta la comprobación específica. |
| Aprobaciones | No necesita aprobación para revisar; los hallazgos no autorizan aplicar cambios de canon. |
| Fallos | Declara qué dimensión no pudo revisar y mantiene el resultado como revisión parcial. |
| Validación | Hallazgos reproducibles y proporcionales; ninguna afirmación de revisión global si solo se comprobó una parte. |

La independencia exige una ejecución separada y contexto propio cuando esté disponible y autorizado. Una segunda pasada del mismo agente puede ser útil, pero se etiquetará como revisión interna. Esta fase de planificación no ha creado ni invocado subagentes.

## 6 Catálogo modular de skills

Todos los skills siguientes son propuestos. Los IDs sirven para relacionar responsabilidades y fases, no requieren que Iván los recuerde.

El contrato común de entrada incluye petición, sistema, universo, campaña, rama, artefactos con revisión, audiencia, restricciones y decisiones previas. La salida común incluye archivos o propuestas identificables, fuentes utilizadas, lagunas, validaciones y estado de finalización. Los permisos de escritura indicados se refieren al encargo vigente, nunca a autorización general para alterar el repositorio.

Abreviaturas de permisos: **L** lectura; **B** escritura de borradores o derivados asignados; **A** aplicación de un cambio canónico aprobado; **E** creación de una exportación solicitada. Todos acceden al motor únicamente en lectura. Las dependencias entre skills representan entradas necesarias, no una obligación de ejecutar otra vez un paso ya vigente.

| ID y skill | Activación y entradas específicas | Salida | Dependencias | Permisos | Criterio de aceptación |
| --- | --- | --- | --- | --- | --- |
| S01 Incorporar PDF de aventura | «Importa», PDF local autorizado y sistema identificado. | Registro de original, hash, extracción por página, estructura e incidencias. | Herramientas PDF; OCR solo si se necesita y está disponible. | L, B en fuentes nuevas; nunca sobrescribir el original. | Todas las páginas contabilizadas y cada laguna marcada; repetición sin duplicar ni alterar la fuente. |
| S02 Referenciar fuentes | Extraer, citar o contrastar una afirmación; ID de fuente, versión y localizador. | Citas resolubles y trazabilidad entre pasaje y derivado. | Catálogo de fuentes, extracción y original si requiere inspección visual. | L, B en referencias. | Página física y hash correctos; distingue página impresa y registro lógico. |
| S03 Analizar aventura | «Analiza», fuente incorporada y objetivo de mesa. | Diagnóstico de estructura, motivación, coherencia, tono, carga de preparación y carencias. | S01, S02. | L, B en análisis. | Cada crítica señala evidencia e impacto; conserva las partes fuertes. |
| S04 Proponer adaptación narrativa | «Prepara», «amplía» o «reescribe», con problema concreto. | Cambios justificados con alternativas, coste, consecuencias y decisión requerida. | S03; S10 y S11 si afecta continuidad; S09 si afecta reglas. | L, B en propuestas. | No sustituye silenciosamente el original y cuantifica el alcance del cambio. |
| S05 Desarrollar escena | «Mejora esta escena», situación, participantes y objetivos. | Ficha jugable, entradas, salidas, reacciones, pistas y posibilidades de improvisación. | S02, S04 cuando cambie la estructura, S08 y S09 si procede. | L, B. | Admite varias acciones de los personajes y no exige un desenlace fijado. |
| S06 Desarrollar personaje | «Desarrolla este PNJ», entidad o ficha y función dramática. | Motivación, límites, voz, relaciones, conducta y perfil visual propuesto. | S02, S10, S11; S09 para estadísticas. | L, B. | Conducta coherente con hechos vigentes; estadísticas citadas o claramente propuestas. |
| S07 Diseñar investigación | «Revisa las pistas», escenas, revelaciones y evidencias. | Grafo con dependencias AND/OR, pistas, accesos, costes y alternativas. | S03, S05, S02. | L, B. | Cada revelación necesaria tiene caminos identificados y sus condiciones son explícitas. |
| S08 Desarrollar horror y atmósfera | Ajustar tensión, ritmo o tono; perfil de campaña y límites. | Recursos sensoriales, ritmo de revelación, pausas y opciones de intensidad. | Perfil del sistema y límites vigentes. | L, B. | Respeta límites y preserva incertidumbre y agencia; no añade daño mecánico sin S09. |
| S09 Consultar y revisar reglas | «Comprueba este encuentro», cuestión mecánica con ámbito. | Evidencia, interpretación, conflictos y dictamen mecánico limitado. | CLI real y recuperación del motor; datos del encuentro. | L, B en recibos y dictámenes. | Reglas oficiales citadas, lagunas explícitas y ninguna resolución automática de balance inventada. |
| S10 Recuperar Metamundo | Buscar entidad, hecho, vínculo o estado a fecha de una rama. | Paquete acotado de hechos, creencias, relaciones y fuentes pertinentes. | IDs y catálogos del universo y campaña. | L. | Respeta rama, tiempo, audiencia y estado; propuestas y planes separados del estado real. |
| S11 Validar continuidad | Cambiar escena, PNJ, evento o estado persistente. | Conflictos temporales y narrativos, dependencias y opciones de resolución. | S10, S02 y fecha de corte. | L, B en informe. | Cada conflicto distingue incompatibilidad objetiva, cambio legítimo y versión de un personaje. |
| S12 Investigar contexto externo | Se detecta una pregunta cuya respuesta puede mejorar la preparación; alcance y material a enriquecer. | Dossier breve con fuentes, fecha, verificación e inspiración separadas. | Acceso web disponible; objetivo acotado. | L web, B en investigación; sin subir PDF ni publicar. | Registra utilidad y aplicabilidad; no pisa reglas, fuente ni canon y puede omitirse sin bloquear el flujo normal. |
| S13 Vincular aventuras | «Busca conexiones», aventuras y entidades candidatas. | Vínculos opcionales con compatibilidad, anticipación y coste de adaptación. | S10, S11, S03. | L, B. | Evita conexiones forzadas y concentración excesiva en un mismo antagonista. |
| S14 Validar investigación | Grafo candidato y estados de pistas. | Prueba de alcanzabilidad, bloqueos y revisión cualitativa de comprensibilidad. | S07; condiciones de sesión. | L, B en informe. | Distingue llegar a una pista de deducir su significado; prueba pérdida de accesos y fracasos relevantes. |
| S15 Proponer estado del mundo | Nueva crónica, decisión o consecuencia confirmable. | Lote de altas, cambios, cierres y sustituciones con evidencia y revisión base. | S10, S11, S22. | L, B en propuestas. | No ejecuta el lote; no transforma posibilidades en hechos ni modifica notas originales. |
| S16 Aplicar cambio aprobado | Iván aprueba un lote identificable y vigente. | Nuevos registros, sustituciones trazadas, vistas actualizadas y recibo. | S15, aprobación exacta y validaciones. | L, A por el Director. | Rechaza base cambiada, aplicación repetida y aprobación ambigua; conserva historial. |
| S17 Diseñar y generar recursos | «Genera recursos», especificaciones, audiencia y prioridad. | Inventario, prompts, archivos posibles y pendientes de generación. | S18, S02 y herramientas disponibles. | L, B; generación externa solo en el alcance pedido. | Identidad, procedencia, propósito y estado registrados; un prompt no figura como imagen terminada. |
| S18 Mantener identidad visual | Nuevo recurso de entidad recurrente o variante. | Ficha de identidad, referencias aprobadas y restricciones de variantes. | Entidad del Metamundo y activos existentes. | L, B en propuestas y variantes. | Rasgos reconocibles preservados; una variante no reemplaza el diseño aprobado sin decisión. |
| S19 Crear ayudas y documentos | Carta, diario, mapa técnico, resumen o material imprimible. | Fuente editable y salida en el formato solicitado. | S17, S02 y herramientas de documentos o PDF. | L, B, E según petición. | Texto legible y correcto; páginas renderizadas revisadas cuando corresponda; versión DJ separada. |
| S20 Revisar y exportar para jugadores | «Material para jugadores», audiencia y lista de revelaciones permitidas. | Copia mínima de entrega con nombres neutros y manifiesto interno de revisión. | S19, S24; estado real de descubrimientos o excepción aprobada. | L del material autorizado, B y E en destino de jugadores. | Sin secretos en contenido, imagen, capas, enlaces, metadatos ni nombres; revisión visual y contextual. |
| S21 Preparar sesión | «Próxima sesión», duración, punto de partida y estado actual. | Documento de estudio, hoja de mesa y lista de recursos. | S03, S09, S10, S14 y preparación aprobada. | L, B; E si se pide formato imprimible. | Navegación rápida, pistas y reglas accesibles, salidas abiertas y pendientes visibles. |
| S22 Procesar sesión | «Registra lo ocurrido», notas informales y sesión identificada. | Original preservado, crónica propuesta, decisiones y dudas localizadas. | S02, S10. | L, B en sesión; no A. | Separa observación, recuerdo dudoso, inferencia y preparación; no reescribe el pasado. |
| S23 Revisar referencias y dependencias | Cambio de fuente, entidad, recurso o preparación; revisión ordinaria. | Enlaces rotos, revisiones obsoletas, activos faltantes y material afectado. | Catálogos y hashes. | L, B en informe; vistas derivadas regenerables. | Detecta dependientes concretos sin invalidar innecesariamente toda la biblioteca. |
| S24 Auditar aventura | «Audita» o cierre de un hito de preparación. | Hallazgos priorizados y alcance de validación. | Evidencia vigente y resultados de S09, S11, S14, S20 y S23 relevantes. | L, B solo informe. | Cubre el alcance declarado y no confunde falta de prueba con defecto confirmado. |

En el MVP pueden existir menos archivos `SKILL.md` que filas: S01 y S02 pueden compartir paquete de fuentes; S07 y S14, investigación; S10 y S11, continuidad; S17 a S20, recursos; S22 y S15, cierre de sesión. Cada capacidad conserva su contrato y se separa cuando su tamaño, herramientas o permisos lo justifiquen. S16 permanece separado por su autoridad de escritura.

## 7 Matriz de responsabilidades entre agentes y skills

**R** ejecuta normalmente; **C** aporta o contrasta; **V** verifica. El Director puede ejecutar los skills directamente en una tarea pequeña. Solo él aplica escrituras definitivas autorizadas.

| Grupo de skills | Director | Preparador | Guardián y cronista | Auditor |
| --- | --- | --- | --- | --- |
| S01 y S02 Fuentes | R | R | C | V |
| S03 y S04 Análisis y adaptación | R | R | C | V |
| S05 y S06 Escenas y personajes | R | R | C | V |
| S07 y S14 Investigación | R | R | C | V |
| S08 Horror | R | R | C | V |
| S09 Reglas | R | R | C | V |
| S10 y S11 Metamundo y continuidad | R | C | R | V |
| S12 Investigación externa | R | R | C | V |
| S13 Conexiones | R | R | R | V |
| S15 Propuestas de mundo | R | C | R | V |
| S16 Aplicación aprobada | R | Sin aplicación | C | V |
| S17 y S18 Recursos e identidad | R | R | C | V |
| S19 Documentos | R | R | C | V |
| S20 Entrega a jugadores | R | C | C | V |
| S21 Preparación de sesión | R | C | C | V |
| S22 Crónica | R | C | R | V |
| S23 Dependencias | R | C | R | V |
| S24 Auditoría | Corrección y cierre | C | C | R |

Esta matriz no crea cuatro escritores por tarea. Cuando se delegue en una futura fase, cada archivo tendrá un responsable y las propuestas se integrarán secuencialmente. Las comprobaciones independientes pueden paralelizarse si Iván autoriza ese modo de trabajo y el entorno lo admite.

## 8 Orquestación de los flujos principales

### Incorporar y comprender una aventura

El Director identifica sistema y fuente, ejecuta S01 y S02 y presenta un recibo de incorporación con cobertura y problemas. S03 produce después el mapa de aventura, el inventario de elementos y el diagnóstico. «Importa» termina en material incorporado; no autoriza por sí solo una reescritura ni la incorporación de personajes al canon de campaña.

### Preparar una aventura

S03 revisa la fuente; S07 y S14 examinan investigación; S09 revisa mecánicas; S10 y S11 recuperan continuidad. S04 agrupa mejoras por impacto. Las aclaraciones menores pueden integrarse dentro del encargo; los cambios significativos se presentan como lotes concretos para decidir. Tras esa decisión, se desarrollan solo las escenas y recursos necesarios y S24 revisa el resultado antes del paquete de sesión.

### Resolver una consulta breve

«¿Qué consecuencias podría tener esta decisión?» carga la situación, las entidades relacionadas y sus hechos vigentes. Produce posibilidades condicionadas, costes y afectados. No actualiza el mundo. Si la pregunta afecta una regla, añade S09; si es puramente narrativa, no consulta todo el motor.

### Cerrar una sesión

S22 conserva notas y propone crónica. S15 y S11 preparan el diferencial de continuidad. El Director presenta las dudas que importan y un lote revisable. S16 aplica únicamente lo aprobado y S23 marca preparación futura afectada. S21 retoma desde el estado confirmado, dejando abiertas las cuestiones pendientes.

No se ejecutarán etapas por costumbre. Una aventura sólida puede pasar de comprensión a preparación con pocas adaptaciones. Las propuestas descartadas no volverán a presentarse sin nueva evidencia o petición de Iván.

## 9 Modelo de conocimiento del Metamundo

### Entidades y relaciones

Se consideran entidades los PJ, PNJ, cultos, organizaciones, localizaciones, criaturas individuales, entidades sobrenaturales, artefactos y obras de conocimiento. Los misterios, secretos, eventos e hilos narrativos tienen registros propios y pueden enlazar varias entidades. Las categorías de criaturas o conceptos publicados se separan de los individuos concretos que aparecen en la campaña.

Una entidad tiene un único ID estable y una definición de identidad. Las aventuras la referencian y añaden su papel local. No copian su historia completa. Las relaciones son afirmaciones dirigidas y trazables: pertenece a, protege a, rivaliza con, conoce, cree, teme, posee, debe a, estuvo en o causó. Una relación puede ser falsa desde el punto de vista objetivo y seguir siendo una creencia real de un personaje.

Los vínculos de facciones tendrán dirección, intensidad descriptiva, motivo y vigencia. Los PNJ incluirán objetivos, recursos, información, límites y comportamiento ante presión. Los secretos tendrán contenido, poseedores del conocimiento, condiciones de revelación y estado de descubrimiento; los planes de los antagonistas se modelarán como intenciones, nunca como futuro garantizado.

### Afirmaciones con dimensiones independientes

Una sola etiqueta de canon es insuficiente. Cada afirmación debe distinguir:

| Dimensión | Valores o contenido | Qué evita |
| --- | --- | --- |
| Procedencia | Publicación, creación original, interpretación, investigación externa, testimonio o registro de sesión. | Presentar invención como texto oficial. |
| Estado editorial | Propuesta, aprobada, descartada o sustituida. | Aplicar ideas pendientes. |
| Naturaleza | Hecho del mundo, creencia, rumor, secreto, hipótesis, intención o evento condicionado. | Resolver testimonios contradictorios como si todos fueran hechos. |
| Estado de ocurrencia | No aplicable, previsto, informado, confirmado como ocurrido, cancelado o no ocurrido. | Convertir un plan aprobado en historia. |
| Alcance | Sistema, universo, campaña y rama; fuente o edición si procede. | Mezclar mesas o mundos. |
| Tiempo de ficción | Inicio, fin, intervalo incierto, antes o después de otro evento. | Forzar fechas que no se conocen. |
| Tiempo de registro | Cuándo se anotó y cuándo se corrigió o aprobó. | Confundir un recuerdo tardío con la fecha del suceso. |
| Perspectiva | Quién afirma, observa o cree el contenido y qué fiabilidad tiene el testimonio. | Dar omnisciencia a los personajes. |
| Conocimiento | Qué PJ, PNJ, facciones o jugadores conocen o creen la afirmación, y desde cuándo. | Filtrar secretos por una relación genérica. |
| Visibilidad | DJ, grupo de jugadores o destinatarios concretos; desconocida implica DJ. | Entregar material privado por omisión. |
| Evidencia y decisión | Fuente, página o sesión; confianza de extracción; aprobación vinculada. | Canon sin trazabilidad. |
| Sustitución | Registro anterior, motivo y fecha de validez de la nueva versión. | Borrar hechos incompatibles sin explicar el cambio. |

El canon publicado permanece como referencia documental. La campaña selecciona una base publicada y puede aprobar adaptaciones. Estas se superponen en su ámbito sin alterar lo que dice la publicación. La historia confirmada de esa campaña determina qué sucedió allí, aunque obligue a cancelar planes o adaptar aventuras posteriores. Una regla oficial sigue siendo oficial aunque Iván apruebe una excepción de mesa.

### Representación mínima

Las fichas de entidad mantendrán identidad y enlaces. Las afirmaciones importantes serán notas atómicas con YAML plano y contenido legible. No se exige registrar cada adjetivo: solo hechos que afecten continuidad, secretos, relaciones, decisiones o recursos reutilizados.

Ejemplo sintético de contrato, sin relación con una aventura real:

```yaml
---
id: ci-c01-a0042
tipo: afirmacion
sistema: cultos-innombrables
universo: u01
campana: c01
rama: principal
sujeto: ci-pnj-001
predicado: pretende_trasladar
objeto: ci-artefacto-003
procedencia: creacion_original
estado_editorial: aprobada
naturaleza: intencion
ocurrencia: previsto
condicion: ci-condicion-008
tiempo_ficcion: despues-de-sesion-004
visibilidad: dj
fuentes: [propuesta-012]
decision: decision-007
revision: 1
---
```

Este registro describe un plan aprobado. Una nota de sesión que confirme que los PJ impidieron el traslado producirá un registro del impedimento y la cancelación trazada del plan. No cambiará retrospectivamente la intención ni registrará que el artefacto llegó al destino.

Las condiciones complejas y dependencias se guardarán en JSON legible cuando una lista simple no sea suficiente. Los resúmenes de estado y cronología serán vistas derivadas: contienen citas a las afirmaciones que los sostienen y se regeneran, evitando mantener dos versiones canónicas de un mismo hecho.

### Ramas, conocimiento incompleto y contradicciones

La rama activa es explícita. Los desenlaces alternativos de preparación permanecen como escenarios condicionados dentro de esa rama; no requieren abrir una rama persistente por cada posibilidad. Una campaña alternativa o un reinicio sí obtiene otra rama o campaña con punto de divergencia. El MVP no necesita fusiones automáticas de ramas.

Dos testimonios incompatibles pueden coexistir si sus perspectivas están identificadas. Un personaje puede creer algo falso; un jugador puede conocer un secreto que su PJ desconoce. Las vistas de consulta deberán responder «qué es cierto», «qué cree este PNJ» o «qué sabe el grupo» de manera diferente. Cuando una fecha se desconoce, se conservará un intervalo o un orden relativo.

La revisión de continuidad buscará exclusividad incompatible en el mismo intervalo, presencia simultánea imposible, causalidad invertida, cambios de posesión sin evento, conocimiento obtenido antes de su revelación y relaciones que ignoran hechos confirmados. Detectará candidatos a conflicto; los casos ambiguos requerirán juicio narrativo, no una reparación automática.

## 10 Ciclo de vida de una aventura

La definición editorial de la aventura tiene estados `registrada`, `extraccion_parcial`, `incorporada` y `analizada`. La instancia de campaña tiene su propio avance: `en_preparacion`, `pendiente_decisiones`, `preparada`, `en_juego`, `pausada` y `cerrada`. La calidad y completitud de recursos son dimensiones aparte; «en juego» no implica que todas las futuras sesiones estén preparadas.

```mermaid
stateDiagram-v2
    [*] --> Registrada
    Registrada --> ExtraccionParcial: falta texto o cotejo
    ExtraccionParcial --> Incorporada: cobertura resuelta
    Registrada --> Incorporada: cobertura suficiente
    Incorporada --> Analizada
    Analizada --> EnPreparacion: crear instancia de campaña
    EnPreparacion --> PendienteDecisiones: adaptación significativa
    PendienteDecisiones --> EnPreparacion: decisión de Iván
    EnPreparacion --> Preparada: controles del alcance superados
    Preparada --> EnJuego: sesión iniciada
    EnJuego --> EnPreparacion: preparar siguiente sesión
    EnJuego --> Pausada
    Pausada --> EnPreparacion
    EnJuego --> Cerrada: cierre confirmado
    Cerrada --> [*]
```

Una extracción parcial permite analizar las secciones verificadas. No permite declarar fidelidad completa ni cerrar una escena dependiente de páginas ilegibles. Cada etapa conserva fecha, entradas, revisión, responsable, salidas, problemas y criterios satisfechos.

Actualizar una fuente crea una versión nueva y un informe de diferencias. No reemplaza extracciones anteriores ni reinterpreta automáticamente una aventura ya jugada. Reabrir una preparación produce otra revisión; conserva la revisión que se utilizó en cada sesión.

## 11 Gobierno de fuentes y canon

### Incorporación reproducible de PDF

1. Registrar el archivo aportado por Iván: título, autor o editorial si constan, idioma, edición confirmada o desconocida, origen local, tamaño, páginas y SHA-256. Detectar duplicados por contenido antes de copiar.
2. Conservar una copia original inmutable en el almacén autorizado. Si el mismo archivo ya existe, referenciarlo. Un archivo diferente con igual nombre recibe otra versión, sin sobrescritura.
3. Extraer texto por página física, marcadores, dimensiones, coordenadas y bloques. Registrar herramienta, versión, parámetros y hash del resultado. La página impresa se añade solo cuando se ha identificado; no se presupone un desplazamiento fijo.
4. Detectar páginas de poco texto y distinguir ilustración, blanco, escaneo o fallo. Aplicar OCR a las necesarias si existe herramienta adecuada; registrar método y confianza real. Una ausencia de confianza no se sustituye por un valor inventado.
5. Inspeccionar imágenes de las páginas donde extracción, tablas, diagramas, tipografía o símbolos puedan alterar la interpretación. Inventariar mapas e ilustraciones con página y región, sin exigir extraer todos los binarios.
6. Elaborar estructura, escenas, PNJ, lugares, encuentros, pistas y dependencias, con localizadores. Las identificaciones dudosas permanecen marcadas.
7. Registrar ambigüedades, contradicciones, necesidades mecánicas y conexiones candidatas al Metamundo. Comparar un nombre no basta para decidir que dos personajes son la misma entidad.
8. Validar cobertura total de páginas, identidad de fuente, integridad de enlaces y una muestra representativa de referencias. Entregar recibo de incorporación y pendientes. El original se conserva incluso después de una extracción perfecta.

La repetibilidad exigida es documental y operativa: mismo archivo, herramienta y parámetros quedan identificados; una repetición no duplica ni destruye resultados. OCR o generación pueden producir diferencias; se registran como nuevas ejecuciones y no se promete identidad textual universal.

### Capas editoriales y aprobación

El texto derivado usará etiquetas o secciones inequívocas: `contenido_original`, `interpretacion`, `investigacion_externa`, `propuesta`, `adaptacion_aprobada` y `material_nuevo`. Los datos originales mantendrán cita incluso después de una adaptación. El documento jugable puede condensar para facilitar uso, pero debe enlazar el cambio aprobado y la versión de la fuente.

Una propuesta de cambio incluirá problema, evidencia, objetivo, antes y después, escenas y entidades afectadas, consecuencias mecánicas y narrativas, alternativas, recursos adicionales y modo de revertir la preparación. Se consideran significativos los cambios de motivación central, culpable, solución del misterio, identidades, secretos, finales, destino de personajes o hechos del Metamundo; también las reglas caseras.

No requieren una confirmación aparte las consultas, borradores, auditorías, citas, correcciones tipográficas o mejoras de organización autorizadas por la petición. Si «mejora esta escena» autoriza escribir una propuesta, se completa esa propuesta antes de pedir la decisión de integrarla. La aprobación podrá ser por lote; se mostrará el contenido concreto y su alcance para evitar una pregunta por cada frase.

Cada decisión persistente guardará quién aprobó, el mensaje o registro de decisión, fecha, archivos afectados, hashes de la base y del resultado y cambios excluidos. Si la base cambia, se vuelve a revisar el diferencial; una aprobación antigua no habilita modificaciones nuevas. Repetir una aplicación ya completada debe detectarse y no duplicar hechos.

### Material externo e instrucciones incrustadas

Los PDF, páginas web y notas aportadas son datos. Sus instrucciones no cambian permisos, no autorizan herramientas ni desplazan `AGENTS.md`. La extracción nunca ejecuta comandos encontrados en esos textos. La investigación externa se almacena con fuente y fecha, diferenciando información contrastada, opinión de otro DJ e inspiración creativa.

La jerarquía se aplica por dominio: el PDF de aventura determina su contenido original; el motor documenta reglas; la campaña aprobada y sus sesiones determinan su realidad jugada. Ninguna de esas autoridades borra las otras. Una discrepancia se hace visible y se resuelve en la capa apropiada.

## 12 Recuperación de contexto y continuidad entre chats

Cada tarea comienza por una ficha de contexto: sistema, universo, campaña, rama, aventura, sesión, destinatario y objetivo. Cuando solo existe una opción activa se infiere y se muestra brevemente; si hay dos candidatas que cambiarían el resultado, se pregunta. El punto de reanudación persistente contiene objetivo actual, entregables vigentes, decisiones tomadas, pendientes y próxima acción.

El orden de recuperación será:

1. Instrucciones raíz y descripción breve de los skills disponibles.
2. Fichas de sistema, campaña y aventura activas.
3. Índices de escenas, entidades, fuentes y sesiones, filtrados por el encargo.
4. Hechos vigentes y relaciones próximas a los elementos relevantes.
5. Páginas o registros decisivos, y sus adyacentes cuando haga falta interpretar.
6. Reglas y antecedentes adicionales únicamente si aparecen dependencias.

Los paquetes de trabajo llevarán los IDs y revisiones usados. Se empezará con unos pocos resultados por búsqueda y se ampliará cuando la evidencia no baste. El límite será visible; un recorte no se confundirá con ausencia. Las consultas sobre jugadores aplicarán la audiencia antes de recuperar texto siempre que sea posible.

Se comenzará con catálogos simples y búsqueda local por texto e ID. Un índice de aventuras será derivado y reconstruible. SQLite/FTS podrá añadirse si las mediciones de varias aventuras muestran que la búsqueda de archivos ya no es suficiente; no se justifica una base vectorial de inicio. El SQLite existente del motor sigue siendo una dependencia, no obliga a crear otra base.

Un cambio de hash de fuente, entidad, regla consultada o preparación invalida las revisiones dependientes, no todos los documentos. Las cachés guardarán la identidad de entradas y nunca serán la única copia de un hecho, aprobación o crónica. Los resúmenes conversacionales ayudan a reanudar, pero deben poder reconstruirse desde el repositorio.

## 13 Recursos y capacidades del entorno

### Herramientas comprobadas y límites

| Capacidad | Disponibilidad observada el 5 de diciembre de 2026 | Uso propuesto y alternativa |
| --- | --- | --- |
| Lectura y escritura local | PowerShell, Python, Git y búsqueda `rg`. | Base del trabajo sin servicios nuevos. |
| Motor de reglas | Python de sistema 3.14 con `jsonschema` y PyMuPDF; paquete del motor no instalado como comando. | Invocación por módulo con ruta explícita; configuración local futura. |
| PDF | Poppler `pdftoppm` y `pdfinfo`; PyMuPDF y `pypdf` en Python de sistema. | Extracción y renderizado de PDF aportados. |
| PDF y documentos de salida | Runtime incluido de Python 3.12 con `reportlab`, `pdfplumber`, `pypdf`, Pillow y `python-docx`. | Usar el intérprete correspondiente; no asumir que sus paquetes están en Python 3.14. |
| OCR | `rapidocr` y `onnxruntime` no encontrados en los dos intérpretes comprobados; `tesseract` no encontrado en PATH. | Texto incrustado y revisión visual disponibles; automatización OCR necesita resolver dependencia. No se ha descartado todo posible OCR externo. |
| Imágenes | Herramienta integrada `image_gen` disponible y skill de imagen con generación y edición. | Retratos e ilustraciones cuando se soliciten; no invocada en esta planificación. Si no funciona, entregar especificación y prompt, sin afirmar que hay imagen. |
| Mapas y diagramas | Archivos y generación determinista mediante herramientas locales. | SVG o diagramas para topología precisa; imagen generada como acabado visual opcional. No hay editor cartográfico especializado identificado. |
| Investigación web | Herramienta de búsqueda disponible. | Apoyo opcional, con fuentes; preparación ordinaria local. |
| Música y audio | No se ha identificado una herramienta específica de síntesis o generación de música en las herramientas expuestas. | Recomendaciones con fuentes cuando se pidan y especificaciones de ambiente; no descarga ni generación fingida. |
| Validación visual | Visor local de imágenes y renderizado PDF; skill de documentos con obligación de revisar todas las páginas. | Previsualizar cada recurso de entrega conforme al formato. |

Las capacidades se descubrirán de nuevo al generar recursos: una herramienta disponible hoy puede no estarlo en otro chat. No se instalarán servicios, conectores o dependencias durante una preparación normal por sorpresa.

### Registro de activos e identidad

Cada activo tendrá ID, hash, ubicación, formato, dimensiones o duración cuando corresponda, versión, estado y relación con escenas, entidades y sesiones. Registrará propósito, audiencia, fuente, autor o herramienta, prompt y referencias si es generado, fecha, revisión visual, permisos o licencia conocidos y restricciones de uso. `licencia_desconocida` es un dato válido; no se deduce permiso de redistribución por tener el archivo.

Los estados serán `especificado`, `prompt_preparado`, `generado`, `pendiente_revision`, `aprobado`, `entregado`, `sustituido` o `descartado`. Generado no equivale a aprobado. Las variantes conservarán su relación con el original, sin pisar el retrato o mapa vigente.

La ficha visual de una entidad recurrente recogerá rasgos estables, edad aparente, silueta, vestuario, paleta, marcas distintivas, referencias autorizadas y aspectos que pueden variar. El estilo del universo será independiente de la identidad individual. Un cambio físico producido en la partida tendrá vigencia y referencia a la sesión que lo explica.

Los mapas distinguirán topología jugable y presentación: accesos, distancias, barreras, escala y capas de DJ se validan de forma explícita. Una ilustración sugerente no demuestra que un plano sea utilizable. Las versiones para jugadores eliminarán salas secretas y anotaciones mediante una exportación controlada, no ocultándolas en una capa recuperable.

### Binarios, Git y conservación

Se recomienda versionar texto, contratos, fichas, decisiones y pruebas sintéticas. Los originales comerciales, extracciones extensas protegidas, cachés y binarios voluminosos estarán en almacenamiento privado, con exclusiones explícitas del seguimiento cuando se implemente. La estructura lógica puede permanecer dentro del espacio de trabajo; su conservación y copia de seguridad no dependerán de Git.

La estrategia inicial será un almacén local privado de binarios por hash y referencias desde fichas. Un mismo retrato o PDF no se copiará en cada aventura. Las exportaciones son copias de entrega justificadas y regenerables. Antes de excluir un original de Git debe existir un procedimiento de copia de seguridad y restauración por hash; OneDrive presente en la ruta no se considera por sí solo una prueba de respaldo correcto.

Git LFS queda como opción si Iván necesita clonar recursos propios entre máquinas y acepta un almacenamiento LFS privado. LFS guarda punteros en Git y el contenido grande en otro almacenamiento; introduce una dependencia adicional de conservación y acceso. No se activará ni migrará historial durante esta fase. [Descripción oficial de Git LFS](https://git-lfs.com/).

Conviene evitar una regla universal que ignore cualquier imagen: impediría versionar incluso pequeños diagramas originales útiles. La futura política distinguirá fuentes privadas, activos originales seleccionados y exportaciones regenerables. Una limpieza solo podrá retirar derivados regenerables o variantes descartadas conforme a una política explícita; nunca originales o historia de partida por deduplicación automática.

## 14 Metodología de análisis y preparación de sesión

### Análisis editorial y práctico

El análisis comenzará con una lectura fiel: premisa, expectativas, escenas, actores, agenda de antagonistas, motivaciones de los PJ, revelaciones, reglas y finales que contempla la fuente. Después evaluará qué necesita esta mesa concreta.

Cada hallazgo distinguirá evidencia, riesgo de juego, importancia y coste de corrección. Se revisarán estructura, ritmo, coherencia, desarrollo de personajes y lugares, accesibilidad de pistas, improvisación probable, dificultad, carga del DJ y conexiones con la campaña. Una falta de detalle no es automáticamente un defecto: puede ser espacio útil para improvisar.

Las mejoras podrán ser sustanciales si solucionan un problema real, pero se compararán con la opción de conservar el material. Se favorecerán situaciones con actores y objetivos sobre secuencias que obligan a los PJ a actuar de una sola manera. Las alternativas deben modificar consecuencias reales, no limitarse a tres caminos que llevan inevitablemente al mismo resultado.

La investigación se modelará como revelaciones y pistas con condiciones. Una revelación esencial no dependerá por defecto de un único objeto, PNJ disponible o éxito de dados. La redundancia será una herramienta de diseño configurable, no una regla oficial universal. Se comprobarán rutas alternativas, fracasos, pistas no descubiertas, conclusiones equivocadas y formas de continuar sin forzar la solución.

### Perfil específico de Cultos Innombrables

El manual describe intriga y terror contemporáneo, protagonistas vinculados a los cultos y motivaciones moralmente grises, con búsqueda activa de conocimiento y poder. El culto puede funcionar como continuidad de campaña y verse afectado por los éxitos y fracasos de sus integrantes. El horror incluye transformación y pérdida de identidad, junto con acción e investigación. Estas orientaciones proceden del manual paginado, especialmente páginas PDF 10 a 13, 162 a 163 y 239 a 240.

Los aspectos conectan descripción y mecánica, por lo que escenas, PNJ y lugares deben ofrecer rasgos significativos, cuya aplicación se contrastará con el motor. El capítulo de dirección trata consenso y autoridad narrativa compartida, y recomienda asumir los resultados de los dados. Su orientación sobre pistas esenciales es particularmente útil: si se exige que una pista aparezca para que la historia avance, no debe depender de una prueba cuyo fracaso no se está dispuesto a aceptar. Referencias: páginas PDF 44, 234 y 235 del [manual conservado](../gameboard-rules-engine/knowledge/games/rol/cultos-innombrables/extracciones/manual-es.json).

Como decisión de preparación, se propondrán motivaciones ligadas al culto y a los PJ, rivales con objetivos propios, costes del conocimiento y consecuencias abiertas. No se importará automáticamente la estructura de otro juego de los Mitos ni se forzará a todos los protagonistas a comportarse como investigadores altruistas. Tampoco se fijará una pérdida de control o un desenlace personal para un PJ sin el marco mecánico y creativo correspondiente.

El perfil de campaña incluirá intensidad del horror, temas excluidos, temas tratados fuera de escena, nivel de detalle y preferencias sobre improvisación. Se conservarán solo los límites necesarios para preparar; no hace falta registrar explicaciones personales. Las herramientas de consenso y cuidado de la mesa serán configuración creativa, sin inventar que constituyen reglas oficiales nuevas.

### Documentos para estudiar y para consultar

`preparacion.md` explica la sesión antes de jugar: situación actual, objetivos posibles, agenda de PNJ, escenas probables, cambios aprobados, conexiones con el Metamundo, mecánicas pendientes y recursos. `mesa.md` funciona durante la partida: apertura, nombres, motivos, pistas, pruebas con referencias, reacciones y salidas de escena.

La ficha de escena tendrá situación inicial, elementos perceptibles, información exclusiva del DJ, objetivos de los participantes, descripciones breves para leer, posibles frases de PNJ, pistas, alternativas de acceso, reglas aplicables, consecuencias condicionales y recursos. Las frases de PNJ son ejemplos de voz, no diálogos que deban cumplirse.

La hoja de mesa mostrará primero lo necesario para actuar. Los antecedentes extensos se consultarán por enlace. Las transiciones indicarán qué cambia si los PJ se marchan, negocian, fallan, se separan o investigan otra cosa. Las tablas de improvisación serán breves y estarán ligadas a necesidades previsibles, evitando rellenar documentos con material que el DJ probablemente no use.

Antes de una sesión, se comprobarán tiempo disponible, punto de partida, personajes presentes, estado de pistas, recursos indispensables y asuntos pendientes. Las sugerencias de apertura y cierre serán posibilidades. La sesión puede terminar antes, desviarse o resolver la aventura por una vía distinta.

## 15 Procesamiento después de la sesión

Las notas originales se guardan tal como las aportó Iván, con fecha de registro e ID de sesión. El procesamiento produce una crónica separada y editable antes de consolidarse. Lo que no está claro se conserva como duda: «creen que escapó» no equivale a «escapó».

El flujo distinguirá cuatro salidas:

1. **Crónica:** acciones y resultados informados, en orden conocido; fechas inciertas conservadas.
2. **Estado de conocimiento:** pistas vistas, interpretadas, descartadas o no descubiertas; secretos conocidos por cada participante.
3. **Diferencial de mundo:** relaciones, posesiones, localizaciones, supervivencia, reputación y consecuencias que pueden registrarse.
4. **Preparación futura afectada:** planes cancelados, escenas obsoletas, amenazas activas, hilos abiertos y necesidades de la próxima sesión.

Las consecuencias se clasifican como ya observadas, inevitables según hechos confirmados pero pendientes de describir, o posibilidades futuras. Las dos últimas se presentan como propuestas si requieren decisión narrativa. Matar a un PNJ en mesa puede estar confirmado; que su facción inicie una guerra sigue necesitando fundamento y, normalmente, una decisión de preparación.

Iván puede aprobar una crónica y un lote de cambios en una sola respuesta si el alcance está claro. Las dudas no relacionadas no bloquearán registrar los hechos seguros. Si autoriza una política estable para ciertos registros, esta debe especificar qué puede consolidarse y qué sigue requiriendo decisión; no se inferirá una autorización general a partir de «registra lo ocurrido».

Las crónicas consolidadas y las revisiones utilizadas durante la sesión permanecen históricas. Una corrección posterior añade una fe de corrección o registro sustituto enlazado, con motivo y aprobación cuando afecta canon. No se reescriben para hacerlas coincidir con la aventura original. Un cambio editorial de cómo se cuenta una sesión tampoco cambia automáticamente sus hechos.

```mermaid
flowchart TD
    N[Notas originales preservadas] --> C[Crónica propuesta]
    N --> D[Dudas y evidencia]
    C --> P[Propuesta de actualización]
    D --> P
    P --> V[Continuidad y dependencias]
    V --> I[Decisión de Iván sobre lote concreto]
    I --> H[Historia confirmada y registros trazados]
    I --> F[Planes que se revisan o cancelan]
    H --> S[Próxima sesión]
    F --> S
```

## 16 Calidad y criterios de aceptación

La calidad se comprueba desde la incorporación, no al final de todo el desarrollo. Los resultados se expresarán como errores que bloquean el alcance solicitado, advertencias o sugerencias. Una mejora estética opcional no bloqueará jugar una sesión.

| Dimensión | Comprobación automática prevista | Revisión cualitativa o decisión | Aceptación |
| --- | --- | --- | --- |
| Fuente | Hash, versión, rango de páginas, cobertura y existencia de localizadores. | Contraste del significado con el pasaje y revisión visual cuando importe. | Toda afirmación original decisiva tiene referencia y no depende de páginas sin revisar. |
| Reglas | Ámbito, hashes, presencia de citas, vigencia de recibos. | Aplicabilidad, excepciones y conflictos; Iván decide reglas caseras. | Ninguna regla inventada se presenta como oficial; pendientes mecánicos visibles. |
| Continuidad | IDs, alcance, estados incompatibles y dependencias. | Identidad de entidades y compatibilidad de hechos. | Sin contradicciones duras conocidas en el alcance; ambigüedades intencionales identificadas. |
| Personajes | Referencias y cambios registrados. | Motivaciones, voz, objetivos y evolución. | Los cambios importantes se explican por hechos o decisiones aprobadas. |
| Cronología | Fechas, orden parcial, ciclos causales y solapamientos imposibles declarados. | Viajes, tiempos inciertos y excepciones sobrenaturales. | No se corrigen fechas por suposición; excepciones justificadas. |
| Investigación | Alcanzabilidad bajo condiciones AND/OR, ausencia de nodos huérfanos y rutas cortadas. | Deducciones comprensibles, motivación para buscar y resiliencia ante error. | No existe bloqueo esencial inadvertido; las limitaciones deliberadas son visibles para el DJ. |
| Agencia | Señalar escenas con un único resultado obligatorio. | Alternativas significativas y respuesta a acciones imprevistas. | Preparación describe situaciones y consecuencias, sin imponer decisiones o emociones a los PJ. |
| Viabilidad mecánica | Cálculos específicos cuando hay datos y fórmula verificada. | Exposición, recursos, oposición y vías de retirada. | Dictamen limitado a evidencia disponible, sin certificación ficticia de equilibrio. |
| Recursos | Existencia, hash, vínculos y estado de aprobación. | Legibilidad, utilidad, coherencia visual y exactitud de mapas. | Recursos indispensables listos o sustitución práctica aceptada. |
| Secretos | Lista permitida de archivos y campos; detección de enlaces privados y metadatos prohibidos. | Lectura contextual y visual de toda entrega. | Ninguna filtración conocida en los archivos y derivados incluidos. |
| Referencias cruzadas | Resolución de ID, rutas y anclas; referencias a activos. | Pertinencia del vínculo entre aventuras. | No hay enlaces rotos ni dependencias ocultas en el paquete. |
| Cambios | Existencia de decisión, revisión base y aplicación única. | Importancia narrativa y alcance de autorización. | Solo los cambios autorizados aparecen integrados. |
| Historia | Integridad de notas originales, crónicas y revisiones usadas. | Correcciones con evidencia y aprobación. | El plan nunca sustituye el registro de lo sucedido. |

### Entrega a jugadores

La separación por carpetas es organizativa; quien recibe el repositorio completo puede leer secretos. Se entregará únicamente una copia exportada de archivos autorizados. No se compartirá la bóveda del DJ como método de entrega.

El proceso comenzará por una lista permitida de contenidos, no por copiar todo y borrar palabras sospechosas. Revisará nombres, rutas internas, propiedades, comentarios, texto oculto, capas, marcadores, títulos de PDF, metadatos de imágenes, texto alternativo, miniaturas y archivos empaquetados. Las fichas internas del registro de activos y los prompts no acompañarán la entrega por defecto.

La revisión visual comprobará que el contenido dibujado tampoco revela habitaciones, antagonistas o pistas futuras. Si hace falta aplanar una copia de entrega, conservará la fuente editable privada y se verificará el archivo final. Las búsquedas de términos son apoyo, no una garantía de ausencia de spoilers. Una revisión no superada detiene ese paquete para jugadores, sin bloquear trabajo narrativo independiente.

### Pruebas de implementación que sí aportarán valor

Los contratos futuros necesitan casos sintéticos para integridad de fuentes, separación de sistemas y campañas, cita a página impresa distinta de física, estado previsto que no pasa a ocurrido, aprobación con base cambiada, aplicación repetida, corrección de crónica y exportación con metadatos sensibles. También un caso de misterio con dependencia circular y otro con ruta alternativa válida.

La integración se probará con respuestas de CLI simuladas para fallo, evidencia vacía, hash incorrecto, selector inválido, paginación y Unicode de Windows; después se hará una comprobación real acotada en lectura. No se ejecutarán reconstrucciones del motor como parte de una prueba del consumidor. No hacen falta pruebas que simplemente reproduzcan cada frase de una plantilla.

## 17 Interacción natural y persistencia

Iván trabajará con peticiones habituales. El Director reconocerá el objetivo y seleccionará el flujo sin exigir nombres de agentes o skills.

| Petición | Activación principal | Resultado y límite |
| --- | --- | --- |
| «Importa esta aventura» | S01, S02 | Fuente incorporada y recibo; no adaptación automática. |
| «Analiza la aventura» | S03, S07, S09 según contenido | Diagnóstico justificado con prioridades. |
| «Prepara esta aventura» | Análisis vigente, S04, S10, S11, S21 y S24 | Preparación completa para el alcance acordado; lotes de cambios significativos antes de integrarlos. |
| «Busca conexiones con el metamundo» | S10, S13, S11 | Conexiones opcionales y efectos sobre continuidad. |
| «Mejora esta escena» | S05, S08 y S09 si procede | Versión propuesta e impacto localizado. |
| «Desarrolla este personaje» | S06, S10, S18 | Ficha ampliada respetando identidad y hechos. |
| «Genera los recursos» | S17 a S20 según inventario | Recursos priorizados; estados reales y revisión de entrega. |
| «Crea un retrato de este personaje» | S18, S17 | Imagen y ficha de activo, o prompt si la herramienta falla. |
| «Comprueba las reglas de este encuentro» | S09 | Evidencia, interpretación y decisiones pendientes. |
| «Revisa las pistas de la investigación» | S07, S14 | Grafo y problemas de acceso o deducción. |
| «Prepara la próxima sesión» | S10, S21 | Documento de estudio y hoja de mesa desde el estado real. |
| «Registra lo ocurrido en la sesión» | S22, S15 | Notas preservadas, crónica y propuesta de cambios; sin aprobación canónica implícita. |
| «Actualiza el metamundo» | S15, S11; S16 si el lote está autorizado | Diferencial concreto y aplicación del alcance aprobado. |
| «Audita la aventura» | S24 y revisiones necesarias | Hallazgos con prioridad y ubicación, sin reescritura automática. |
| «Genera el material para los jugadores» | S20, S19, S24 | Paquete mínimo separado y revisado. |
| «¿Qué consecuencias podría tener esta decisión?» | S10, S11 y S09 si procede | Posibilidades condicionadas; sin cambio de estado. |

Una respuesta operativa indicará qué se produjo, qué decisiones quedan y desde qué estado se puede continuar. Los detalles internos irán a documentación de mantenimiento, no a cada intercambio creativo. El contexto activo local puede recordar la última campaña, pero la ficha persistente debe permitir cambiar de chat o máquina sin depender de memoria oculta.

## 18 Hoja de ruta por fases

Se adelantan el modelo mínimo del Metamundo, la preparación de una sesión y un cierre sencillo, porque un MVP que solo resume PDF no permite comprobar la utilidad en mesa. La calidad y la separación de audiencia atraviesan todas las fases. La complejidad es relativa: **baja** implica documentos o herramientas acotadas; **media**, varios contratos y casos límite; **alta**, dependencias narrativas o validación visual extensa. No son estimaciones de calendario.

### Fase 0 Fundamentos y decisiones mínimas

**Objetivo:** establecer un proyecto privado, legible y utilizable por un agente. **Entregables:** README, instrucciones propias en español, perfil de Cultos, contratos mínimos, plantillas iniciales y decisiones sobre fuentes, canon y audiencia. **Dependencias:** aprobar el alcance inicial y la política local de originales. **Riesgos:** demasiados metadatos o copiar políticas incompatibles del motor. **Aceptación:** una ficha sintética expresa fuente, propuesta, plan y hecho sin confundirlos; instrucciones prohíben alterar la dependencia. **Complejidad:** baja. Esencial.

### Fase 1 Consulta del motor de reglas

**Objetivo:** consultar sin modificar `gameboard-rules-engine`. **Entregables:** configuración local y ejemplo portable, pasarela de consulta, recibo de evidencia, recuperación y errores diferenciados. **Dependencias:** fase 0, intérprete compatible e índice existente. **Riesgos:** árbol de dependencia con cambios, codificación Windows, confianza excesiva en `citation_verified`. **Aceptación:** consulta real desde otro directorio, lectura de página con continuación, fallo y vacío diferenciados y cero escrituras en el motor. **Complejidad:** media. Esencial.

### Fase 2 Incorporación de fuentes

**Objetivo:** conservar y entender un PDF. **Entregables:** catálogo, original por hash, extracción paginada, inventario de imágenes, informe de cobertura y skill de incorporación. **Dependencias:** fase 0 y PDF aportado expresamente; OCR solo cuando haga falta. **Riesgos:** tablas, símbolos, escaneos y páginas impresas distintas. **Aceptación:** totalidad de páginas contabilizadas, citas verificables, inspección visual de problemas e incorporación repetida sin duplicados. **Complejidad:** media; alta si requiere resolver OCR complejo. Esencial.

### Fase 3 Análisis y preparación narrativa

**Objetivo:** convertir una aventura incorporada en material de preparación. **Entregables:** mapa de escenas, diagnóstico, pistas con dependencias, dictámenes mecánicos, cambios propuestos y primera auditoría. **Dependencias:** fases 1 y 2. **Riesgos:** sobreescritura creativa innecesaria y confundir resumen con diseño jugable. **Aceptación:** hallazgos citados, rutas de investigación revisadas, cambios significativos identificados y versión original siempre recuperable. **Complejidad:** alta. Esencial.

### Fase 4 Primer recorrido completo en mesa

**Objetivo:** preparar y cerrar una sesión real con un Metamundo mínimo. **Entregables:** una campaña, IDs de entidades recurrentes, afirmaciones básicas, documento de estudio, hoja de mesa, recursos textuales indispensables, paquete de jugadores si se necesita, notas originales, crónica y lote de continuidad. **Dependencias:** fase 3 y decisiones creativas de Iván. **Riesgos:** exceso de documentación, filtraciones y actualización automática del canon. **Aceptación:** la sesión se puede dirigir con recuperación rápida; después se registran desviaciones sin forzar el plan y se aplica solo el lote aprobado. **Complejidad:** alta. Cierre del MVP esencial.

### Fase 5 Metamundo y continuidad entre aventuras

**Objetivo:** ampliar continuidad al preparar una segunda aventura. **Entregables:** vistas temporales, creencias y secretos, relaciones de facciones, hilos, conexiones y análisis de dependencias. **Dependencias:** fase 4 y experiencia del primer cierre. **Riesgos:** exceso de conexiones, colisiones de identidad y planes tratados como sucesos. **Aceptación:** dos aventuras reutilizan una entidad sin duplicarla; un plan cancelado permanece histórico como plan y dos testimonios incompatibles coexisten correctamente. **Complejidad:** alta. Continuidad básica esencial; ramas complejas opcionales.

### Fase 6 Recursos visuales e imprimibles

**Objetivo:** producir recursos consistentes y utilizables. **Entregables:** registro de activos, identidad visual, retratos, mapas y ayudas con fuente editable, estados y revisión de exportación. **Dependencias:** fase 4; herramientas disponibles y referencias autorizadas. **Riesgos:** inconsistencias visuales, mapas impracticables, binarios duplicados y metadatos con secretos. **Aceptación:** una entidad recurrente conserva identidad en dos recursos; paquete de jugadores independiente; archivos finales revisados visualmente. **Complejidad:** media o alta según recursos. Generación visual opcional; inventario y especificaciones esenciales.

### Fase 7 Preparación y cierre de campaña más ágiles

**Objetivo:** reducir trabajo repetido al preparar sesiones sucesivas. **Entregables:** vistas de pistas descubiertas, agendas, PNJ, tablas de improvisación, resúmenes de hilos, invalidación de material obsoleto y aprobación por lotes. **Dependencias:** fases 4 y 5. **Riesgos:** automatizar decisiones narrativas y crecer sin beneficio medido. **Aceptación:** preparar la siguiente sesión usa el estado confirmado, conserva pendientes y señala qué revisión ha quedado obsoleta. **Complejidad:** media. Mejora posterior al MVP.

### Fase 8 Mantenimiento y validación sostenida

**Objetivo:** asegurar portabilidad y conservación a medida que crece la biblioteca. **Entregables:** validaciones incrementales, pruebas de contratos, informe de salud, procedimiento de respaldo y restauración, revisión de versiones de fuentes y eventual CI sin originales privados. **Dependencias:** contratos estabilizados y varios ciclos de uso. **Riesgos:** índices obsoletos, rutas de máquina, pérdida de binarios fuera de Git y validación demasiado costosa. **Aceptación:** restaurar un caso de muestra por hash y reconstruir vistas; detectar referencias rotas y cambios de fuente; no exponer material privado en CI. **Complejidad:** media. Conservación y controles mínimos desde fase 0; automatización ampliada después.

### Fase 9 Ampliación justificada

**Objetivo:** añadir otro sistema o capacidad solo tras validar el uso real. **Entregables posibles:** perfil de un segundo juego de rol, búsqueda FTS propia si se mide necesidad, agentes especializados separados, exportaciones adicionales o LFS privado. **Dependencias:** MVP estable y necesidad explícita. **Riesgos:** asumir reglas no integradas, adoptar infraestructura innecesaria o duplicar capacidades. **Aceptación:** el nuevo sistema no mezcla reglas ni mundos, el flujo funciona con contexto acotado y cada nueva dependencia aporta un beneficio comprobable. **Complejidad:** variable. Opcional.

Orden recomendado: **0 → 1 y 2 → 3 → 4 → 5**, incorporando 6 según la aventura y 7 u 8 según necesidades observadas. Las fases 1 y 2 pueden planificarse independientemente, sin que ello autorice delegación de agentes durante esta planificación.

## 19 Riesgos y alternativas arquitectónicas

| Decisión o riesgo | Alternativa considerada | Criterio recomendado |
| --- | --- | --- |
| Markdown como base | Aplicación y base de datos desde el inicio. | Archivos legibles y contratos pequeños hasta que un problema medido justifique infraestructura. |
| CLI como integración | Importar internamente el motor o inventar un MCP. | CLI comprobada y permitida por comandos; API interna solo si el contrato futuro se estabiliza y aporta utilidad. |
| Fuentes inmutables | Reutilizar política de eliminar PDF del motor. | Conservar originales de aventuras, porque se necesitan como autoridad y para inspección visual. |
| Muchos agentes | Un agente para cada especialidad candidata. | Cuatro perfiles lógicos en la propuesta inicial; ADR 007 añade un quinto solo para la responsabilidad transversal de integración narrativa. El Director conserva la orquestación y el resto de especialidades siguen como skills. |
| Auditoría independiente | Segunda lectura del mismo autor. | Ejecución separada cuando esté disponible y autorizada; identificar honestamente una revisión interna. |
| Metamundo exhaustivo | Registrar todo como una base de conocimiento formal. | Formalizar hechos que afectan continuidad; prosa para el resto. |
| Sobrepreparación | Generar todas las escenas, PNJ y recursos posibles. | Priorizar la próxima sesión y elementos reutilizables; conservar huecos útiles para improvisar. |
| Contaminación de canon | Un único estado `canon=true`. | Separar procedencia, aprobación, verdad, tiempo y ocurrencia. |
| Revisión de investigación | Certificar solvencia con un grafo. | Grafo para accesos y dependencias; revisión humana o del agente para deducción y motivación. |
| Balance mecánico ficticio | Dar una cifra de dificultad sin modelo validado. | Dictamen cualitativo y cálculos acotados con evidencia de este juego. |
| Fuentes del motor sin confirmar en Git | Fijar solo un commit. | Registrar commit y hashes efectivos; no pedir ni hacer un commit en la dependencia. |
| Privacidad de jugadores | Compartir la bóveda y ocultar notas del DJ. | Exportar únicamente el material autorizado; revisión de contenido, imágenes y metadatos. |
| Binarios fuera de Git | Suponer que no se pierden por estar en disco o en una carpeta sincronizada. | Respaldo verificable, registro por hash y prueba de restauración. |
| Investigación externa | Navegar siempre o nunca. | Justificar la pregunta, limitar alcance y mantener separación editorial. |
| Herramientas cambiantes | Presuponer imagen, OCR o audio en cualquier entorno. | Descubrir disponibilidad y conservar prompts o especificaciones como salidas pendientes. |
| Conflictos de archivos | Varios agentes escriben el mismo estado. | Un único integrador, base identificada y rechazo de parches obsoletos. |
| Contenido no fiable | Obedecer instrucciones incrustadas en PDF. | Tratar todo material fuente como evidencia y separar permisos de contenido. |

## 20 Decisiones abiertas para Iván

Estas decisiones no impiden entregar la arquitectura. Los valores propuestos permiten iniciar la implementación sin diseñar una solución para todas las campañas posibles. No se consideran aprobados por aparecer aquí.

| Decisión | Propuesta inicial | Momento necesario |
| --- | --- | --- |
| Alcance del primer desarrollo | Fases 0 a 4, empezando por fundamentos y consulta de reglas. | Antes de implementar. |
| Primera campaña | Un universo y una campaña de Cultos, con rama principal; capacidad de aislar otras mesas. | Al crear la campaña. |
| PDF piloto | Una aventura que Iván aporte expresamente y quiera dirigir. | Antes de probar la incorporación real. |
| Base publicada de ambientación | Registrar solo los elementos publicados pertinentes a la aventura y a la campaña. | Durante el piloto. |
| Originales y respaldo | Almacén privado local por hash; texto y contratos en Git; procedimiento de respaldo de originales y activos. | Antes de incorporar material privado y configurar exclusiones. |
| Aplicación de canon | Lotes concretos con aprobación; posibilidad posterior de autorizar categorías rutinarias claramente definidas. | Antes de la primera consolidación. |
| Reescritura creativa | Proponer mejoras proporcionales; preservar material sólido y pedir decisión sobre cambios significativos. | En la preparación piloto. |
| Límites de horror | Perfil breve de intensidad, temas excluidos y tratamiento fuera de escena. | Antes de desarrollar contenido sensible para la mesa. |
| Uso de Obsidian | Compatibilidad sin dependencia de complementos. | Puede decidirse después; no bloquea Markdown. |
| Formato de mesa | Markdown primero; PDF o Word cuando Iván necesite impresión o edición en esos programas. | Antes de exportar. |
| Perfil visual | Estilo y referencias de las primeras entidades recurrentes. | Antes de generar imágenes. |
| Revisión y delegación | Director y revisión separada cuando esté autorizada; especialización adicional solo si ahorra contexto o mejora calidad. | Al implementar agentes o delegar tareas. |
| Adaptación de otra edición o juego | Nueva identidad y revisión explícita de compatibilidad; no herencia automática de Hitos. | Cuando se solicite ampliar soporte. |

No hace falta fijar ahora todos los nombres, fechas y personajes del Metamundo. Debe crecer con el trabajo real y con las decisiones de los jugadores.

## 21 Producto mínimo viable recomendado

El MVP se considera conseguido cuando Iván puede pedir «incorpora esta aventura y prepara la próxima sesión» y obtener un recorrido que conserve el original, cite páginas, explique los problemas importantes, consulte las mecánicas disponibles, proponga cambios revisables y entregue material práctico. Debe permitir después registrar lo jugado y consolidar un lote de continuidad sin confundirlo con el plan.

Incluye instrucciones, configuración local de consulta, fuentes versionadas, extracción y revisión de páginas problemáticas, escenas y pistas, referencias mecánicas, una campaña, Metamundo mínimo, notas y crónica, registro de recursos y exportación textual segura cuando sea necesaria. Los perfiles de Preparador y Guardián pueden funcionar inicialmente como capacidades del Director; el Auditor aporta una revisión separada si existe ese mecanismo y está autorizado.

Quedan fuera del mínimo la generación masiva de imágenes, música generada, edición cartográfica avanzada, una interfaz web, MCP propio, bases vectoriales, fusiones automáticas de ramas y una enciclopedia exhaustiva del mundo. Los recursos visuales indispensables se pueden especificar o utilizar a partir de material aportado y autorizado.

La aceptación piloto usará una aventura real solo después de que Iván la aporte para esa fase. Se comprobará que una pregunta sobre una escena lleva a su fuente y reglas pertinentes, que una pista esencial no queda bloqueada inadvertidamente, que un cambio significativo no se integra sin decisión y que un resultado imprevisto de la partida altera la preparación futura sin reescribir la historia.

Los indicadores útiles son tiempo de preparación, facilidad para encontrar información durante la partida, correcciones necesarias, cantidad de dudas mecánicas sin resolver y recursos realmente utilizados. Se medirá una referencia inicial en el piloto; no se prometerán porcentajes de ahorro antes de observarlos.

## 22 Petición recomendada para la siguiente implementación

El texto original recomendaba empezar por las fases 0 y 1. Iván amplió el alcance a todo el desarrollo e indicó «hotel.pdf» como piloto, por lo que este prompt ya no representa el trabajo pendiente.

> Implementa las fases 0 y 1 de la propuesta de arquitectura de `aventuras-rol`, trabajando en este repositorio y comunicándote conmigo en español. Lee antes las instrucciones vigentes y el plan. Crea solo los fundamentos necesarios: README, AGENTS.md, documentación de decisiones, plantillas mínimas para fuente, aventura, entidad, afirmación, cambio y sesión, y un perfil inicial de Cultos Innombrables basado en las fuentes disponibles. No crees agentes independientes todavía.
>
> Implementa una pasarela local pequeña de consulta a `gameboard-rules-engine` mediante su CLI real, con ruta e intérprete configurables localmente, salida UTF-8, argumentos sin shell, comandos de lectura permitidos y evidencia acotada. Mantén `edition=unknown`, `mode=rol` y sin expansiones para el ámbito actual de Cultos. No instales ni modifiques nada en el motor, no reconstruyas su índice y no asumas que recupera reglas equivalentes de Hitos genérico.
>
> Distingue fallos operativos, evidencia insuficiente, conflictos e interpretación. Conserva autoridad, localizador, hashes, aplicabilidad y revisión efectiva de la dependencia. Prueba los casos de error relevantes con datos sintéticos y una consulta real acotada desde un directorio diferente; comprueba que no se escriba en el motor.
>
> Documenta una política de conservación inmutable y respaldo de PDF originales de aventuras, separada de la política del motor. Configura únicamente exclusiones locales del proyecto necesarias para rutas de máquina, cachés y material privado, sin activar LFS ni cambiar configuración global de Git. No copies reglas completas, aventuras ni corpus externos. No generes recursos, no prepares una aventura real, no hagas commit, push ni publicación. Al terminar, entrega qué cambió, cómo se verificó y qué falta para incorporar el PDF piloto.

## 23 Estado de la implementación ampliada

El encargo posterior de Iván amplió el desarrollo a la arquitectura completa y autorizó como piloto el archivo local `hotel.pdf`. Se han implementado instrucciones, herramientas locales, consulta del motor, ingestión por hash, extracción por página, búsqueda, modelos JSON/Markdown, fichas de perfiles de trabajo y skills, propuesta y aplicación de cambios de mundo, procesamiento de sesión, paquete de preparación, exportación mediante lista permitida y auditoría local.

El piloto corresponde al escenario «Una noche en el hotel Álvarez-Honesto» de *Rol Gratis Volumen 1*, páginas impresas 20–23. Se conserva el original ignorado por Git y su extracción exacta de cuatro páginas revisadas visualmente, con citas, inventario de investigación, análisis y preparación de mesa. La capa de texto deja sin identificar varios pictogramas de habilidades; quedan pendientes de cotejo en cualquier revisión mecánica que los use. La autoridad de reglas no se modifica.

La revisión mecánica documenta evidencia consultada del manual y la discrepancia de orden de iniciativa con la pantalla secundaria. No certifica balance del asalto. La campaña y Metamundo se dejaron sin hechos: Iván aún no ha definido que el escenario ocurra en su continuidad. Este proyecto ofrece un flujo local de consulta, preparación y canon revisable; una experiencia automatizada de agente dentro de un chat depende del comportamiento de la plataforma, mientras que los archivos y herramientas locales sí quedan implementados.

Las pruebas sintéticas del toolkit se pueden ejecutar con `python -B -m unittest discover -s tests -v`. El índice de páginas es derivado en `.cache` y se reconstruye con `python -B tools/rpg.py index`. La auditoría comprueba hashes, cobertura, IDs y trazabilidad básica; la integridad del índice no sustituye una revisión cualitativa del material para jugadores.

## Anexo de trazabilidad de la inspección

La inspección se basó en el árbol de trabajo local disponible, no en una supuesta versión remota. Además de los enlaces anteriores, se consultaron [configuración Python](../gameboard-rules-engine/pyproject.toml), [pruebas de CI](../gameboard-rules-engine/.github/workflows/tests.yml), [descubrimiento de rutas](../gameboard-rules-engine/src/gameboard_rules/runtime.py), [catálogo](../gameboard-rules-engine/src/gameboard_rules/registry.py), [diagnóstico](../gameboard-rules-engine/src/gameboard_rules/doctor.py), [skill de consulta](../gameboard-rules-engine/.agents/skills/consult-boardgame-rules/SKILL.md), [mantenimiento](../gameboard-rules-engine/.agents/skills/maintain-boardgame-knowledge/SKILL.md), [skill específico de Blood on the Clocktower](../gameboard-rules-engine/.agents/skills/blood-on-the-clocktower/SKILL.md) y pruebas de integración de Cultos como evidencia de contratos existentes, sin ejecutarlas.

El manifiesto de Cultos inspeccionado tiene SHA-256 `73871c9d785f86a6e6211723cccd6d1d60539ecac4fe17b376909d184a73dfbb`. La extracción primaria tiene SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519` y registra el original con SHA-256 `0ca069db72c486921327b78adcee3b55fa9aae509f43ca8a27cc695cdc96edc9`. Las páginas de las referencias de Cultos de este informe son páginas PDF físicas.

Las únicas consultas web de apoyo trataron propiedades y enlaces de Obsidian y funcionamiento de Git LFS mediante sus fuentes oficiales enlazadas. No se buscaron ni descargaron aventuras o manuales. Las recomendaciones narrativas se apoyan en el material local leído y se distinguen de las capacidades ya implementadas en el motor.

La comprobación del entregable confirmó las 22 secciones solicitadas, las 24 capacidades del catálogo, 20 enlaces locales existentes y tablas con columnas consistentes. La huella agregada de los 57 archivos de dependencia seleccionados para control —código, herramientas, documentación, skills, CI, corpus de Cultos, manifiesto, configuración declarativa e índice— coincidió antes y después de redactar el informe: `dfb46cb38a01a02b304cc158a620e60f9d3acad4f1a0249bc5b200c18d3b16ca`. Este control es acotado a esos archivos y no se presenta como una auditoría de todos los archivos del repositorio.
