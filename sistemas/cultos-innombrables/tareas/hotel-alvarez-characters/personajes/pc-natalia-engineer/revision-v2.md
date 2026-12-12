# Ingeniera de Natalia: revisión oscura v2

9 de diciembre de 2026. Iván corrige el tono: «Suena muy poco demente, quiero algo más oscuro, algo que transmita el horror de su locura». La petición íntegra se conserva en `correccion-original-v2.md`; su SHA-256 figura en las dependencias del registro. La versión anterior de `personaje.json` se conserva byte a byte como `personaje-v1.json`. Los documentos y el concepto originales no se sobrescriben.

## Desarrollo propuesto

Su convicción es que los cuerpos son máquinas mal ensambladas. Interpreta el dolor como indicio de una pieza que debería sustituirse y estudia el movimiento de las personas como un mecanismo. Sus cuadernos mezclan despieces humanos y planos industriales. Junto a cada dibujo hay dos columnas, «conservar» y «sustituir»; en el suyo apenas queda nada en la primera.

Percibe un tic irregular incluso después de apagar las máquinas y teme que proceda de dentro de su cuerpo. Llama La Corrección a su proyecto inconcluso. Su afecto por los compañeros convive con la tentación de arreglar aquello que le parece defectuoso en ellos; el miedo reside también en notar que cada vez le cuesta más entender sus objeciones.

La voz propuesta es serena y consoladora, con vocabulario de mantenimiento al hablar del dolor. Cita: **«No te muevas. Todavía puedo arreglarte»**. Complicación: **«Ve averías donde los demás ven personas»**. El combate destaca la precisión sobre apoyos y articulaciones, con el aspecto **Golpear las articulaciones**.

Se proponen hitos, comportamientos y percepciones para revisión; la petición de oscuridad no equivale a aprobación de cada detalle. No se fija una causa objetiva del tic, un contacto sobrenatural pasado ni actos de violencia ya cometidos. La Corrección no es una máquina funcional concedida. Los rudimentos verdaderos de Ocultismo conservan su fuente documental por acordar, separados de la convicción del personaje.

La intensidad puede expresarse solo mediante dibujos, silencios y vocabulario, o incluir la tentación de corregir su propio cuerpo, según acuerden Natalia e Iván. No constan límites concretos de la mesa para horror corporal. No se impone una lesión, agresión contra compañeros ni emoción a los otros PJ. Se puede reducir el detalle o pausar su representación. Esto no introduce reglas de daño o cordura.

## Cambios mecánicos y contexto conservado

Se reformulan los cuatro rasgos, cuatro hitos, cita, complicación y cuatro nombres de habilidades con sus motivos narrativos. Las categorías y todas las puntuaciones permanecen idénticas a v1: características 20, habilidades 40, Combate 7, Ingeniería mecánica 7, Drama 5, Defensa 18, Iniciativa 9, Resistencia 18, Estabilidad Mental 18 y Degeneración 0. No se compra ninguna habilidad arcana ni se concede una capacidad de incapacitación automática.

Nombre vacío y pertenencia a El Coro de la Última Escena conservados. No se alteran fichas de Alan o Isidora, la aventura, canon ni crónica. El registro mantiene referencias y hashes de esos materiales y enlaza la corrección con la revisión anterior.

La huella viva del motor y el SHA-256 del manual siguen coincidiendo con v1; recibo en `evidencia/referencias-vivas-v2.json`. Las referencias ya leídas de v1 siguen siendo pertinentes: manual primario, páginas físicas 20-23 y 25-26 para características, hitos y habilidades; 28-29 para cita, Drama, derivadas y complicación. La nueva complicación y los nombres como aspectos requieren valoración del DJ. No se infiere que el retrato oscuro reduzca automáticamente la Estabilidad Mental o aumente Degeneración.

## Comprobaciones y revisión pendiente

`validacion-v2.json` no contiene errores estructurales o aritméticos. Conserva dos avisos: glifos de categorías perdidos en la extracción, y revisión de arcanas/equipo. Las ocho categorías básicas siguen cubiertas; la fila adicional es Profesión, con icono editorial. No hay arcanas; el equipo sigue propuesto para valoración del DJ, sin daño de arma ni protección concedidos. Iván y Natalia deben revisar especialmente los aspectos, hitos, complicación, fuente de Ocultismo y alcance del horror corporal.

Se generan desde el JSON `introduccion-jugador-v2.md`, `dossier-privado-dj-v2.md` y `ficha-cultos-v2.pdf`. El PDF oficial editable tiene una página sin anexo; conserva la plantilla y su hash. Se normaliza el título de metadatos de la salida para identificar revisión y jugadora sin asignar nombre al personaje. Al reabrirlo se comprueban 226 campos y widgets únicos, valores coincidentes, apariencias de los campos rellenos y rectángulos originales de cabecera. La revisión visual completa de la página renderizada con Poppler confirma texto legible, culto completo, nombre vacío e icono de Profesión sin recortes ni solapamientos. Los avisos de sustitución de fuentes no producen defectos visibles.

Los textos públicos, campos y metadatos se revisaron sin secretos del hotel, notas privadas del DJ o enlaces al dossier. El recibo técnico y el hash de la salida están en `comprobacion-pdf-v2.json`. Se entrega un borrador revisado; no se crea un paquete de exportación final ni se modifica ninguna fuente original.
