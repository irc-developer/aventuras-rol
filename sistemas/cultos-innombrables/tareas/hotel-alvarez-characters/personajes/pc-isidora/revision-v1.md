# Isidora — revisión v1

7 de diciembre de 2026. Segundo personaje de la partida del Hotel Álvarez-Honesto. Jugadora: **Paula**. Borrador para revisión de Iván y Paula.

## Concepto y confirmaciones

Se conserva el mensaje íntegro de Paula en [concepto-original.md](concepto-original.md), con sus tres etiquetas horarias, barras inversas y SHA-256 en el [registro estructurado](personaje.json). Las etiquetas originales no indican año. Iván confirma después: «Isidora y sí, es del coro para la partida del hotel». La asignación a Paula, el nombre, la pertenencia a **El Coro de la Última Escena** (`faction-coro-ultima-escena`) y la partida están establecidos para este borrador.

El núcleo es una bibliotecaria de apariencia aburrida que juega al póker por las noches y busca dinero para pagar grandes deudas. No hay contradicción entre su discreción y una buena capacidad social. Tampoco se deduce de las deudas que sea mala jugadora, que tenga una adicción diagnosticada o que vaya a traicionar al grupo.

La propuesta desarrolla dos facetas compatibles: saber encontrar información y saber ocultar cuánto le importa lo que está ocurriendo. La urgencia económica puede hacer atractivos los negocios turbios; los límites y decisiones concretas siguen perteneciendo a Paula.

## Propuesta mecánica

| Característica | Valor | Rasgo propuesto |
| --- | ---: | --- |
| Fortaleza | 3 | Vida sedentaria |
| Reflejos | 4 | Gestos medidos |
| Voluntad | 6 | No mostrar el apuro |
| Intelecto | 7 | Memoria de catálogo |

| Categoría | Habilidad | Valor |
| --- | --- | ---: |
| Forma física | Cargar cajas de libros | 2 |
| Combate | Ponerse a cubierto | 1 |
| Interacción | Negociar con educación | 6 |
| Percepción | Leer los rostros | 7 |
| Subterfugio | Cara de póker | 7 |
| Cultura | Ratón de biblioteca | 6 |
| Profesión | Bibliotecaria | 6 |
| Ocultismo | Lecturas ocultistas | 1 |
| Profesión adicional | Póker | 4 |

Suma: **20 puntos de características, 40 de habilidades y Drama 5**. Las puntuaciones altas de percepción y subterfugio son propuestas destacadas, no datos aportados por Paula. Póker 4 expresa técnica competente; su puntuación no determina el balance de sus partidas. La técnica, el engaño y la observación conservan funciones distintas: no se suman automáticamente entre sí.

Derivadas comprobadas: Aguante 6; Resistencia 18; Defensa 11; Iniciativa 7; Entereza 9; Estabilidad Mental 27; daño a distancia +0 y cuerpo a cuerpo +1; Degeneración 0. No se asignan habilidades arcanas.

Cita propuesta: **«Solo necesito recuperar lo mío»**. Complicación propuesta: **«Deudas de juego que su sueldo no puede cubrir»**. Los cuatro hitos son propuestas biográficas; no se consideran aprobados por reproducir parte del concepto.

## Revisión solicitada a Iván y Paula

1. **Ocultismo 1 y su origen por lecturas.** Iván confirmó nombre, culto y partida, pero no respondió a esta parte de la consulta. Se propone un rudimento verdadero, sin tomo concreto, poderes ni encuentros vividos. No se atribuye automáticamente a su pertenencia al Coro. Si se prefiere 0, hará falta acordar la excepción de trasfondo y redistribuir ese punto antes de regenerar la ficha.
2. **Póker como Profesión adicional.** El manual permite proponer nuevas profesiones con acuerdo del DJ (PDF físico 28 / impresa 26). Revisar su alcance junto con Bibliotecaria: técnica del juego y cálculo de apuestas frente a archivo, catálogo y localización de información. Los contactos, fondos restringidos y permisos no quedan concedidos.
3. **Aspectos y biografía.** Revisar cuatro hitos, rasgos, nombres de habilidades, puntuaciones destacadas, cita y complicación. La deuda no impone apostar de nuevo, aceptar cualquier encargo o perjudicar a compañeros.
4. **Deuda y recursos.** Concretar acreedores, importe o escala, presión temporal y límites de Isidora. Revisar teléfono, libreta, bolígrafo, baraja y acceso laboral propuestos. No se fija un acreedor del Coro ni se añade violencia previa.
5. **Avisos del validador.** Revisar cobertura de las ocho categorías porque la extracción del manual pierde iconos. Se han contrastado sus funciones en el texto de PDF 25 y sus ejemplos en 24; el PDF usa los iconos editoriales de la plantilla. El segundo aviso pide revisar equipo y capacidades arcanas: no se propone ninguna arcana y el equipo sigue pendiente de acuerdo.

## Encaje con la partida y el grupo

Isidora puede investigar documentos, advertir gestos o cambios y negociar sin depender del combate. Su profesión exige fuentes o acceso real: no revela por sí sola información del hotel ni identifica automáticamente lo sobrenatural.

Con Alan comparte motivación económica, observación y capacidad investigadora. Alan se centra en biomedicina; Isidora, en documentación y farol. La coincidencia no exige cambiar ninguno de los conceptos. Ambos son débiles en combate; faltan los otros conceptos para valorar al grupo completo. El comando `party` no detectó conflictos textuales, pero tampoco evalúa reparto de protagonismo o supervivencia.

El dossier privado propone que pueda negociar un pago por el encargo. No concede una recompensa: S00 solo establece que el Coro asume la compra del objeto. La afiliación confirmada no determina rango, iniciación, relación individual con Mara o conocimiento previo. Se referencian los documentos vigentes con sus hashes en el JSON; no se modifica la aventura ni se crean entidades de campaña.

## Comprobaciones y límites

El [informe de validación](validacion-v1.json) devuelve `valid_pending_game_master_review`, sin errores. Se consultó el estado vivo del motor, cuya revisión y hash del manual coinciden con el perfil. La [evidencia de reglas](evidencia-reglas-v1.json) registra ámbito, autoridad, páginas físicas, horas de lectura, integridad y limitaciones. Se usa el manual primario, no una pantalla secundaria. La extracción no sustituye un cotejo visual del PDF original del manual.

La ficha oficial tiene **una página y 226 campos/widgets únicos**. Tras guardarla se reabrió: valores canónicos y widgets coinciden, los textos rellenos tienen apariencia y los rectángulos de cabecera son los originales. Se inspeccionó toda la página renderizada con Poppler: nombre, concepto, cita y culto sobre sus líneas; textos legibles; hitos completos; icono de Profesión visible junto a Póker; sin recortes ni solapamientos. Los avisos de sustitución de fuentes de Poppler no produjeron defectos visibles. El PDF conserva la edición interactiva y el SHA-256 de la plantilla sigue intacto.

La introducción se deriva mediante lista permitida y se ha leído contra spoilers: no contiene secretos del hotel, texto privado del dossier, rutas internas ni enlaces reservados. Los metadatos de la ficha solo contienen identificación del personaje, estado de borrador y créditos heredados de la plantilla. Esto es una revisión local, no una exportación final para Paula.

## Archivos

- [Ficha editable v1](ficha-isidora-v1.pdf).
- [Introducción para Paula, borrador v1](introduccion-jugador-v1.md).
- [Dossier privado del DJ](dossier-dj-v1.md).
- [Registro fuente](personaje.json), [validación](validacion-v1.json), [evidencia](evidencia-reglas-v1.json) y [recibo de integridad](entrega-v1.json).

Estado: pendiente de revisión del DJ y de Paula. No se ha aplicado canon, crónica, exportación a jugadores, commit, push ni publicación. El personaje de Alan y las fuentes preexistentes permanecen sin cambios por esta tarea.
