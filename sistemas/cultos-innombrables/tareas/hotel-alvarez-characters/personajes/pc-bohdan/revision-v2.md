# Bohdan — combate y familia, revisión v2

10 de diciembre de 2026. **Borrador privado para Pedro e Iván.** Registro vigente: [personaje.json](personaje.json). La petición literal de Iván se conserva en [cambio-original-v2.md](cambio-original-v2.md), con hash en las dependencias. Se preserva el registro anterior byte a byte en [personaje-v1.json](personaje-v1.json), junto con los documentos v1. El concepto original de Pedro permanece intacto.

## Combatiente con especialidad de disparo

Iván pide que Bohdan, agente de la KGB en esta ficción, sea otro combatiente del grupo y sepa disparar. **Tiro con pistola 7** sustituye Defensa personal 3 como habilidad básica de Combate. La puntuación se utiliza también para otros ataques y defensa; el aspecto específico destaca al utilizar pistola. Es la función de la categoría de Combate en el manual, PDF físico 22 y 25, no una nueva clase o habilidad que abarque todo el espionaje.

Se equilibra la distribución para mantener las reglas de creación: características por 20 puntos, nueve habilidades por 40 y Drama 5. La autorización del cambio de enfoque no se extiende a las propuestas anteriores pendientes. Los valores concretos de esta revisión son el desarrollo del encargo, disponible para revisión del DJ y Pedro.

| Característica | v1 | v2 |
| --- | ---: | ---: |
| Fortaleza | 3 | 4 |
| Reflejos | 5 | 6 |
| Voluntad | 6 | 5 |
| Intelecto | 6 | 5 |

| Habilidad / categoría | v1 | v2 |
| --- | ---: | ---: |
| Mantenerse en forma / Forma física | 3 | 4 |
| Defensa personal → Tiro con pistola / Combate | 3 | 7 |
| Ganarse la confianza / Interacción | 5 | 4 |
| Atento a los detalles / Percepción | 6 | 5 |
| Torpeza fingida / Subterfugio | 7 | 6 |
| Lector de historia / Cultura | 4 | 4 |
| Bibliotecario / Profesión | 6 | 6 |
| Lecturas de ocultismo / Ocultismo | 1 | 1 |
| Análisis de inteligencia / Profesión | 5 | 3 |

Su competencia de bibliotecario y la tapadera siguen siendo efectivas. Comparado con Valeria Tuercas, ambos tienen Combate 7; ella tiene el aspecto Golpear las articulaciones y Bohdan, Tiro con pistola. La ficha de Valeria no se modifica.

Derivadas v2, con redondeo hacia abajo: Aguante `4 + ⌊5/2⌋ = 6`; Resistencia `18`; Defensa `6 + máx(4,7) + 5 = 18`; Iniciativa `6 + ⌊5/2⌋ = 8`; Entereza `5 + ⌊5/2⌋ = 7`; Estabilidad Mental `21`; daño adicional cuerpo a cuerpo `⌊(4+7)/4⌋ = +2`, a distancia `⌊7/4⌋ = +1`; Degeneración `0`. No se modifica Drama ni se adquiere magia.

Se incluye una pistola corriente como propuesta de equipo a revisar por Iván; su modelo, disponibilidad y daño de arma no están fijados. La bonificación al daño a distancia es la derivada personal, no el daño total de un disparo. Los campos de arma de la ficha siguen sin cumplimentar mientras el arma concreta esté pendiente.

## Familia e hitos

Iván pide un hito relacionado con su familia en Rusia. Se desarrolla **«Antes de partir, prometió a su hermana en Rusia que volvería»**. La hermana y la promesa son propuesta narrativa nueva; no proceden del mensaje original de Pedro. Nombre, ciudad, edad y conocimiento de la doble vida quedan abiertos. No se añade trauma ni una amenaza contra la familia.

Se mantiene el número oficial de cuatro hitos (manual, PDF físico 21), reorganizando los anteriores:

1. Se formó en tiro con pistola como agente de la KGB.
2. Antes de partir, prometió a su hermana en Rusia que volvería.
3. Se asentó aquí bajo la identidad de un bibliotecario.
4. Se infiltró en el Coro por una misión para su nación.

KGB se registra ahora según la indicación expresa de Iván para el personaje. La revisión no hace afirmaciones históricas sobre el servicio real. La ubicación familiar en Rusia no fija automáticamente ciudad de nacimiento o ciudadanía. La infiltración en el Coro y la misión general conservan su alcance; los otros personajes no conocen estos secretos automáticamente.

## Fuentes, comprobación y revisión del DJ

Ámbito: Hitos / `cultos-innombrables` / edición `unknown` / modo `rol` / sin expansiones. Se vuelve a ejecutar `tools/characters.py references`: [estado vivo v2](evidencia/referencias-vivas-v2.json). Coinciden hash del manual y huella del motor con la evidencia de creación ya recuperada. Se leen los recibos completos de las páginas físicas 21–25 y 28–29 para hitos, habilidades, funciones, presupuestos y derivadas; las referencias de características (20), salud (54) y equipo (63) conservan sus recibos y hashes. No se modifica el motor externo.

La [validación v2](validacion-v2.json) no presenta errores y conserva los dos avisos: categorías con glifos perdidos en la extracción y revisión manual de equipo/capacidades arcanas. Las categorías están identificadas expresamente; esta versión no tiene habilidades arcanas. El PDF original del manual sigue sin estar disponible para cotejo visual. La validación comprueba estructura y aritmética; no sustituye la revisión del DJ.

Para Iván y Pedro: revisar el reparto v2, el detalle de la hermana y la promesa, el alcance de Análisis de inteligencia 3 y la pistola propuesta. Ocultismo 1 y su fuente, la complicación y los demás pendientes de v1 conservan su estado; esta petición no los confirma. No se solicita de nuevo autorización para efectuar los cambios de combate y familia ya encargados.

Se regeneran [introducción privada para Pedro](introduccion-pedro-v2.md), [dossier del DJ](dossier-dj-v2.md) y ficha oficial editable. La introducción deriva de la lista permitida y se revisa contra secretos de otros personajes y de la aventura. La ficha tiene una página y conserva nombre y culto sobre sus líneas, el icono editorial de Profesión en la novena habilidad y los campos editables. La [comprobación PDF](comprobacion-pdf-v2.json) registra valores, widgets, apariencias, integridad de plantilla e inspección visual. Los avisos de fuentes de Poppler no producen defectos visibles en la página revisada.

Las dependencias y los hashes de las salidas quedan en el registro y [manifiesto v2](manifest-v2.json). Los manifiestos v1 conservan sus hashes originales; su entrada histórica `personaje.json` se resuelve en la copia `personaje-v1.json` para comprobar esa revisión. No se exportan estos borradores al grupo ni se actualizan canon, Metamundo o crónica.
