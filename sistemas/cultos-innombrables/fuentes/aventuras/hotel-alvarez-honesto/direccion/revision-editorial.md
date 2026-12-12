# Edición de revisión del guion completo

**Revisión 3 — 10 de diciembre de 2026.** Añadida en S00 una única nota privada de dirección con la certeza de Mara sobre la tapadera de Bohdan, basada en su lectura del lenguaje no verbal y sus movimientos de asesino. Es trasfondo expresamente aprobado por Iván, sin diálogo, tirada, confrontación ni cambio del encargo por este motivo. No atribuye a Mara conocimiento de la identidad real o misión de Bohdan y no divulga la certeza al Coro ni a los otros PJ. La expectativa de que no traicionen a Mara queda como premisa de preparación, no como hecho jugado. Decisión y límites: `../tareas/trasfondo-mara-bohdan/decision-v1.json`. Dependencias vigentes: `dependencias-v3.json`. La versión previa se conserva en `versiones/2026-12-09/`.

**Revisión 2 — 9 de diciembre de 2026.** A petición de Iván, el reparto esencial se ha ampliado y trasladado a una página propia antes de S00, con enlace desde el índice. Contiene 12 fichas con descripción, conducta y objetivo: once PNJ (Marcos y Carlos comparten ficha) y dos grupos, Fraternita y retoños. Los bloques de las 12 escenas permanecen idénticos a la revisión anterior. El Word y sus fuentes editoriales previas se conservan en `versiones/2026-12-05/`.

La entrega es `guion-completo.docx`, publicación derivada para el Director de Juego. Reúne 12 escenas: S00, S01–S06, S07a, S07b y S08–S10, en el orden de consulta vigente. El documento no sustituye los guiones ni aprueba sus propuestas pendientes. No se han modificado originales, versiones anteriores, otras aventuras, campaña, Metamundo, Metatrama ni motor de reglas.

## Selección editorial

- Se han usado S00 v2 y los once guiones v2 del índice vigente. Las hojas rápidas, fichas base, preparación, distribución, áreas, inventario de recursos y referencia de tiradas aportan el contexto compartido. Las revisiones anteriores se conservan como historia, sin superponerlas a v2.
- Se conservan aperturas, parlamentos, condiciones, pistas, consecuencias, recursos y transiciones. Se consolidan las instrucciones genéricas sobre conocimiento y ubicación; cada frase duplicada entre descripción y bloque hablado aparece una sola vez.
- Se omiten metadatos técnicos, registros de decisiones, argumentos de desarrollo, avisos repetidos y listas de recursos inexistentes. La procedencia y los hashes vigentes se conservan en `dependencias-v3.json`, fuera del guion jugable; los manifiestos v1 y v2 conservan los registros anteriores.
- Se han separado acotaciones que aún aparecían dentro de bloques para leer: pausas de S00, instrucciones de S06 y S09, y parte privada de la apertura de S02. No se ha añadido narración, diálogo ni dificultad nuevos.
- Las intervenciones locales permanecen junto a sus escenas; combate, urgencias, magia y uso voluntario del Sillón se reúnen como referencias compartidas. El reparto tiene ahora una página propia. Las combinaciones propuestas por DJ y las adaptaciones autorizadas se distinguen de la fuente publicada.
- Las descripciones de Elvira (menuda y nerviosa) y Absalón (delgado, cadavérico e inquietante) proceden de sus fichas publicadas. Para los secundarios se resume su función y conducta conocidas, sin crear aspectos físicos ni agendas ocultas. Los objetivos del personal describen sus tareas; donde no existe agenda individual se indica. `reparto-personajes.json` conserva localizadores por ficha y se incorpora a la generación reproducible.
- R01 y R05 se citan como recursos separados y se conservan en sus ubicaciones existentes. No se incrustan ni duplican mapas o imágenes. R05 es orientación de jugadores; R01 es privado del DJ.

## Cuestiones que requieren revisión de Iván

- **Flauta:** grado, dificultad, coste y resolución del despertar/control de cuatro criaturas. No se ha resuelto por éxito automático.
- **Elvira en combate:** elegir entre la ficha publicada y un recálculo explícito por las discrepancias en Resistencia y daño. La entrega ordinaria no depende de combatirla.
- **S07b:** decidir si se utiliza el incendio y, en tal caso, su origen, zonas, propagación y reacción posible. Permanece incluida como variante inactiva.
- **Granadas:** escoger un tratamiento antes de usarlas, sin superponer cálculos. PNJ sin ficha: concretar oposición antes de cualquier enfrentamiento numérico.
- **S10:** la dificultad 30 autorizada para S00 no se ha extendido al epílogo.
- **Logística:** cita, identificación, contacto con Mara y destino posterior; custodia, llave y traslado de la caja. No se han inventado para cerrar el documento.
- **Alcance del desarrollo:** los guiones posteriores a S00 son breves. No hay parlamentos desarrollados adicionales para Carlos, Blanca y Eneko; esta consolidación no los crea. No constan duración acordada, fichas definitivas de PJ ni equilibrio confirmado del asalto.

## Formato y comprobaciones

A4 vertical, blanco y negro, Arial 11, márgenes de 18 mm, interlineado 1,08 y separación compacta; fichas de reparto a 1,05, también Arial 11. Estilos nativos de título y encabezado; estilos de narración y diálogo con sangría. Las condiciones se mantienen con el párrafo siguiente, los párrafos cortos y filas de tabla no se dividen y está activo el control de viudas y huérfanas. Las escenas fluyen sin saltos automáticos; el reparto, S00 y las referencias compartidas comienzan página. El reparto ocupa un bloque delimitado por saltos de página, con cada ficha indivisible; su ajuste visual a una página sigue sin poder verificarse.

El cuerpo, índice y tablas contienen **8.230 palabras**, según el recuento reproducible de palabras OOXML; excluye encabezado y pie y puede diferir ligeramente del contador de Word. No se indica un número de páginas sin verificar.

Comprobaciones completadas: apertura con `python-docx`, integridad ZIP/OOXML, 12 escenas en orden, 13 enlaces internos y marcadores válidos, 13 campos PAGEREF (12 escenas y reparto), campo PAGE en el pie y STYLEREF en el encabezado. Dos tablas dentro de los 174 mm de ancho útil; sin imágenes incrustadas, fondos ni sombreados. Cotejados 94 fragmentos entre comillas o dialogados de los guiones vigentes, sin omisiones de diálogo. Verificados hashes del original, extracción y R05 y el ámbito de los 20 recibos mecánicos heredados. Las 12 fichas del reparto tienen los tres campos solicitados y referencias de procedencia. Todo el contenido editorial coincide con la copia anterior salvo la nota privada aprobada de S00; el reparto, parlamentos, sucesos y mecánicas permanecen iguales.

La revisión independiente anterior del perfil Auditor comprobó contenido y estructura y dio dictamen favorable sobre el Word v1 SHA-256 `9a62276597e1310285d6776971d8797fbda504c599e201091bdf5fe27faac409`, después de corregir las referencias internas de S00 y una pausa mal clasificada. Ese dictamen corresponde a la revisión conservada en el archivo; no certifica equilibrio ni cierra pendientes creativos o mecánicos. La revisión v2 tiene SHA-256 `74eaa760bdb04e3573389f6567ab36074d74c8c5c10b1d171a9407c864d9e175`. La revisión actual v3 tiene SHA-256 `20d4ee93f22c7bd5453807f4c35da5b94a52a2479016e735ccf093f48771efee` y comprobación local del cambio exacto autorizado; no se atribuye al Auditor una revisión independiente nueva.

El Auditor ha revisado también el cambio exacto de v2 y emitido dictamen favorable: las 12 fichas reflejan sus fuentes, sin objetivos ni decisiones nuevas; el Word coincide con el contenido editorial y sitúa el reparto antes de S00, con saltos y acceso desde el índice. La limitación visual permanece.

**Límite visual:** se ha vuelto a intentar el renderizador empaquetado `render_docx.py` para v2, pero falta `soffice.exe` y no está registrado `Word.Application`. El registro está en `revision-visual/intento-renderizado-v2.txt`. No se han podido inspeccionar páginas renderizadas, verificar saltos visuales ni contar páginas reales. No se ha generado un PDF final. El Word solicita actualizar campos al abrir; si no se actualizan automáticamente, usar **Ctrl+A, F9**. Hasta entonces, el índice muestra un guion largo en lugar de cifras no verificadas; sus enlaces sí permiten navegar. Tras editar, actualizar de nuevo los campos antes de imprimir.

## Regeneración

Usar el Python del runtime obtenido mediante `load_workspace_dependencies`, con `python-docx` ya disponible. No se han instalado dependencias ni se utiliza red.

1. `python -B preparar-contenido.py` reconstruye la selección editorial, reutiliza los fragmentos de S00 v2 e incorpora `reparto-personajes.json` y la decisión privada Mara–Bohdan. Es un paso opcional: sobrescribe `contenido-editorial.json` con la selección codificada.
2. `python -B generar-guion.py` crea el Word desde `contenido-editorial.json` y escribe comprobaciones estructurales.
3. `python -B validar-guion.py` coteja diálogos, fuentes y recursos y registra las dependencias y hashes.

Los tres scripts resuelven sus rutas desde su propia ubicación. Para corregir fichas del reparto, modificar `reparto-personajes.json` y ejecutar los tres pasos. Para otra corrección editorial, modificar el JSON y ejecutar los pasos 2 y 3; para hacerla persistente también al paso 1, incorporar el mismo cambio a `preparar-contenido.py`. El Word se puede editar directamente; sus cambios no se importan automáticamente al JSON.

Los archivos de comprobación y este informe son privados del DJ. No constituyen una exportación para jugadores.
