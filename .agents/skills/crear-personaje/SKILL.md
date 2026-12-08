---
name: crear-personaje
description: Transforma un concepto libre de jugador en un borrador de personaje trazable, narrativo y mecánicamente revisable.
---

## Entrada y preservación

Conserva el texto íntegro del jugador como `concepto-original.md`. Distingue en el registro `explicit_requests`, `interpretations` y `new_proposals`. No corrijas silenciosamente el concepto ni añadas trauma o exposición sobrenatural por defecto. Pregunta solo por ambigüedades que cambien de forma sustancial la fantasía, las decisiones, el conocimiento sobrenatural o la integración con la aventura.

## Proceso

1. Confirma sistema, edición, modo, aventura, rama, audiencia y estado del grupo a partir de la petición y del contexto vigente; pregunta solo por lo que realmente falte. Para Cultos usa exclusivamente Hitos / `cultos-innombrables` / `unknown` / `rol` / sin expansiones.
2. Escribe una lectura breve del concepto en lenguaje corriente. Señala contradicciones materiales y ofrece alternativas narrativas sin pedir al jugador que distribuya puntos.
3. Desarrolla motivaciones, recursos, límites, relaciones y comportamiento bajo presión. Conserva debilidades útiles y un estilo distinto al combate cuando el concepto lo pida.
4. Recupera reglas con el skill `consultar-reglas`. Ejecuta `python -B tools/characters.py references` para verificar el estado vivo, huella y hash del manual. Si el manual cambió, detén la generación mecánica y prepara una nueva revisión del adaptador. Antes de cerrar cálculos, lee las páginas citadas y verifica autoridad, localizador físico, hash, alcance y pertinencia. El manual primario prevalece; la pantalla y los cotejos son secundarios.
5. Propón cada elección mecánica desde el concepto. Traza cada decisión con `rules_references`; conserva el motivo narrativo de cada puntuación. Usa el inventario vivo de referencias y `validate` para estructura y aritmética. El validador local no certifica por sí solo la legalidad del juego.
6. Contrasta requisitos de aventura y composición del grupo. Recupera el culto acordado para el personaje y registra su identificador y nombre público; completa el campo de la ficha cuando la pertenencia esté establecida por Iván o por el contexto autorizado. Si solo existe un posible vínculo, mantenlo como propuesta y pregunta antes de presentarlo como establecido. No deduzcas recursos, rango, iniciación ni conocimientos de esa pertenencia. Trata coincidencias de grupo como conversación opcional, no como defectos. No vincules el personaje al Metamundo automáticamente.
7. Solicita revisión del DJ para decisiones que el manual delega al DJ y para cada aviso del validador. Luego prepara por separado la introducción/referencia del jugador, el dossier del DJ y el informe de validación.
8. Revisa nombres, conocimiento, enlaces, metadatos y audiencia. Usa la lista permitida del generador de Markdown para jugadores y `exportar-jugadores` solo cuando se solicite una entrega aprobada.

## Perfil mecánico de Cultos Innombrables

La creación oficial consultada ofrece concepto, cuatro características (20 puntos; valores 1–10), cuatro hitos biográficos, cuarenta puntos de habilidades (1–10; normalmente 7–12 habilidades), una cita, Drama 5 y una complicación inicial. Las categorías básicas son Forma física, Combate, Interacción, Percepción, Subterfugio, Cultura, Profesión y Ocultismo. El manual permite algunas excepciones con aprobación del DJ. Las habilidades arcanas se adquieren como habilidades y afectan a Degeneración. Consulta las referencias exactas registradas por el modelo; estas notas no sustituyen al manual.

Calcula solo los valores cubiertos por referencias leídas. Categorías con iconos ausentes, prerrequisitos arcanos, equipo, recursos, excepciones de campaña y adecuación de aspectos requieren revisión del DJ. Si una búsqueda devuelve vacío o falla, aplica el procedimiento de recuperación del skill `consultar-reglas`; nunca lo interpretes como ausencia de regla.

## Ficha oficial en PDF

Usa `sheet-pdf` para rellenar la plantilla oficial editable. Consulta [las instrucciones de regeneración](../../../sistemas/cultos-innombrables/tareas/generador-personajes/REGENERAR-FICHA.md) al generar o corregir su presentación. Conserva la plantilla y su hash; corrige el adaptador para que la solución se aplique a las siguientes fichas.

- **Cabecera:** los valores de Nombre, Concepto, Culto y Cita se escriben sobre sus respectivas líneas. En la plantilla verificada, los rectángulos originales ya ocupan esa posición; no los bajes debajo de las etiquetas. Comprueba las líneas en el PDF renderizado, además de los valores del formulario.
- **Culto:** comprueba que el nombre público acordado figure tanto en el JSON como en la ficha. Un campo vacío debe corresponder a una decisión realmente pendiente, no a contexto que se haya pasado por alto.
- **Habilidades adicionales:** conserva su categoría y representa su icono también en la fila libre. Reutiliza el símbolo editorial de la categoría, sin inventar uno por el nombre de la especialidad ni añadir un campo interactivo duplicado. Si el contenido pasa a un anexo, identifica allí su categoría.
- **Comprobación:** reabre el PDF para verificar campos, widgets y apariencias; renderiza e inspecciona cada página. Revisa en especial cabecera, culto, iconos y textos largos. Conserva la revisión anterior y genera otra cuando Iván solicite correcciones.

## Materiales y almacenamiento

Usa `sistemas/<sistema>/tareas/<tarea>/personajes/<id>/` para el concepto, JSON de trabajo, dossier, hoja de revisión y documentos de esa aventura. Conserva un registro estructurado como fuente de verdad y deriva las vistas desde él. La Markdown para jugador es una vista de lista permitida; sigue requiriendo lectura humana contra spoilers antes de exportar. No incluyas material de DJ en una entrega.

## Aceptación

El jugador reconoce su concepto en el personaje; las dudas importantes están contestadas o marcadas; la matemática comprobada coincide con reglas citadas; las decisiones dependientes del DJ siguen pendientes hasta revisión; la vista del jugador no contiene secretos del DJ; los documentos pueden regenerarse desde el JSON sin cambiar el original; y la ficha renderizada tiene la cabecera sobre las líneas, el culto acordado y las categorías de habilidad identificables.
