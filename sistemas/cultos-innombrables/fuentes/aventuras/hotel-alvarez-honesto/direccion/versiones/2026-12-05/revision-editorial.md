# Edición de revisión del guion completo

La entrega es `guion-completo.docx`, publicación derivada para el Director de Juego. Reúne 12 escenas: S00, S01–S06, S07a, S07b y S08–S10, en el orden de consulta vigente. El documento no sustituye los guiones ni aprueba sus propuestas pendientes. No se han modificado originales, versiones anteriores, otras aventuras, campaña, Metamundo, Metatrama ni motor de reglas.

## Selección editorial

- Se han usado S00 v2 y los once guiones v2 del índice vigente. Las hojas rápidas, fichas base, preparación, distribución, áreas, inventario de recursos y referencia de tiradas aportan el contexto compartido. Las revisiones anteriores se conservan como historia, sin superponerlas a v2.
- Se conservan aperturas, parlamentos, condiciones, pistas, consecuencias, recursos y transiciones. Se consolidan las instrucciones genéricas sobre conocimiento y ubicación; cada frase duplicada entre descripción y bloque hablado aparece una sola vez.
- Se omiten metadatos técnicos, registros de decisiones, argumentos de desarrollo, avisos repetidos y listas de recursos inexistentes. La procedencia y los hashes se conservan en `dependencias-v1.json`, fuera del guion jugable.
- Se han separado acotaciones que aún aparecían dentro de bloques para leer: pausas de S00, instrucciones de S06 y S09, y parte privada de la apertura de S02. No se ha añadido narración, diálogo ni dificultad nuevos.
- Las intervenciones locales permanecen junto a sus escenas; reparto, combate, urgencias, magia y uso voluntario del Sillón se reúnen como referencias compartidas. Las combinaciones propuestas por DJ y las adaptaciones autorizadas se distinguen de la fuente publicada.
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

A4 vertical, blanco y negro, Arial 11, márgenes de 18 mm, interlineado 1,08 y separación compacta. Estilos nativos de título y encabezado; estilos de narración y diálogo con sangría. Las condiciones se mantienen con el párrafo siguiente, los párrafos cortos y filas de tabla no se dividen y está activo el control de viudas y huérfanas. Las escenas fluyen sin saltos automáticos; solo S00 y las referencias compartidas comienzan página.

El cuerpo, índice y tablas contienen **7.794 palabras**, según el recuento reproducible de palabras OOXML; excluye encabezado y pie y puede diferir ligeramente del contador de Word. No se indica un número de páginas sin verificar.

Comprobaciones completadas: apertura con `python-docx`, integridad ZIP/OOXML, 12 escenas en orden, 12 enlaces internos y marcadores válidos, 12 campos PAGEREF, campo PAGE en el pie y STYLEREF en el encabezado. Tres tablas dentro de los 174 mm de ancho útil; sin imágenes incrustadas, fondos ni sombreados. Cotejados 94 fragmentos entre comillas o dialogados de los guiones vigentes, sin omisiones de diálogo. Verificados hashes del original, extracción y R05 y el ámbito de los 20 recibos mecánicos heredados.

La revisión independiente del perfil Auditor comprobó contenido y estructura y dio dictamen favorable sobre el Word SHA-256 `9a62276597e1310285d6776971d8797fbda504c599e201091bdf5fe27faac409`, después de corregir las referencias internas de S00 y una pausa mal clasificada. Este dictamen permite entregar la edición de revisión; no certifica el equilibrio ni cierra los pendientes creativos o mecánicos.

**Límite visual:** se intentó el renderizador empaquetado `render_docx.py`, pero falta `soffice.exe` y no está registrado `Word.Application`. No se han podido inspeccionar páginas renderizadas, verificar saltos visuales ni contar páginas reales. No se ha generado un PDF final. El Word solicita actualizar campos al abrir; si no se actualizan automáticamente, usar **Ctrl+A, F9**. Hasta entonces, el índice muestra un guion largo en lugar de cifras no verificadas; sus enlaces sí permiten navegar. Tras editar, actualizar de nuevo los campos antes de imprimir.

## Regeneración

Usar el Python del runtime obtenido mediante `load_workspace_dependencies`, con `python-docx` ya disponible. No se han instalado dependencias ni se utiliza red.

1. `python -B preparar-contenido.py` reconstruye la selección editorial y reutiliza los fragmentos de S00 v2. Es un paso opcional: sobrescribe `contenido-editorial.json` con la selección codificada.
2. `python -B generar-guion.py` crea el Word desde `contenido-editorial.json` y escribe comprobaciones estructurales.
3. `python -B validar-guion.py` coteja diálogos, fuentes y recursos y registra las dependencias y hashes.

Los tres scripts resuelven sus rutas desde su propia ubicación. Para una corrección editorial, modificar el JSON y ejecutar los pasos 2 y 3; para hacerla persistente también al paso 1, incorporar el mismo cambio a `preparar-contenido.py`. El Word se puede editar directamente; sus cambios no se importan automáticamente al JSON.

Los archivos de comprobación y este informe son privados del DJ. No constituyen una exportación para jugadores.
