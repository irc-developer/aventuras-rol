# Bohdan — revisión del borrador v1

10 de diciembre de 2026. **Privado para Iván y Pedro. Estado: revisión del DJ.** Registro de trabajo: [personaje.json](personaje.json). No es canon ni una crónica de hechos jugados.

## Qué está definido

El [concepto original de Pedro](concepto-original.md) conserva los ocho mensajes sin corregir su redacción; su SHA-256, localizador y condiciones de transcripción constan en el registro. Bohdan tiene unos 35 años, procede de Europa del este y lleva años con la tapadera de bibliotecario que trabaja con textos antiguos para compañeros de universidad. Representa a alguien patoso y alegre para acercarse a objetos e información que quiere repatriar para su nación. KGB es la referencia de estilo aportada, no un servicio asignado.

Iván [confirma la infiltración en el Coro](decision-infiltracion-v1.md) por esa misión. Se refleja El Coro de la Última Escena en el registro y la ficha. Esa confirmación no establece país, servicio, rango, iniciación, recursos, conocimientos sobrenaturales ni una orden sobre el Sillón. No se asigna a los demás personajes conocimiento de la infiltración.

## Lectura y decisiones de interpretación propuestas

La tapadera funciona porque Bohdan sabe hacer el trabajo y ha aprendido a parecer inofensivo. Un despiste puede justificar una pregunta o una vuelta a un archivo, pero su utilidad depende de la situación y de cómo respondan los demás. Cuando urge actuar, Pedro puede mantener la máscara o mostrar su precisión y arriesgar la identidad. El personaje conserva capacidad de decisión.

Neutral malo es una duda de Pedro. El espionaje y la lealtad nacional no bastan para resolverla: falta saber qué daños está dispuesto a causar y qué límites se impone. Se conserva como pregunta narrativa, sin añadir un sistema de alineamiento. Tampoco se presupone que su procedencia justifique crueldad o una nacionalidad concreta.

La complicación propuesta, **Atrapado en su propia tapadera**, permite que mantener una identidad tenga costes: no poder reclamar una competencia, explicar dónde estaba o justificar un interés sin provocar preguntas. Su aplicación necesita un perjuicio real y revisión del DJ; no obliga a traicionar al grupo ni concede Drama por cada despiste representado.

## Mecánica propuesta y evidencia

Ámbito: Hitos / `cultos-innombrables` / edición `unknown` / modo `rol` / sin expansiones. Se comprobó el estado vivo con `python -B tools/characters.py references` y se recuperaron páginas completas mediante `tools/rpg.py rules read`, sin modificar el motor externo. [Referencias vivas y huella](evidencia/referencias-vivas-v1.json); los recibos de las páginas se conservan en `evidencia/` y se enlazan con SHA-256 en el registro.

| Elección | Propuesta y motivo | Manual, PDF físico |
| --- | --- | --- |
| Características | Fortaleza 3, Reflejos 5, Voluntad 6, Intelecto 6: capacidad física ordinaria, coordinación deliberada, paciencia y análisis. Suma 20. | 20 |
| Habilidades | Nueve habilidades por 40 puntos; las ocho categorías básicas están representadas. Subterfugio 7 sostiene la actuación; Percepción 6 y Bibliotecario 6, el trabajo de obtención. | 22–26 |
| Segunda profesión | Análisis de inteligencia 5: contraste de fuentes, fiabilidad e informes. No equivale a todas las capacidades de un agente. Profesión nueva pendiente del DJ. | 23, 25, 28 |
| Ocultismo | 1 propuesto; requiere conocimiento verdadero y una fuente acordada. El concepto no lo establece. No hay habilidades arcanas. | 28–29 |
| Hitos y aspectos | Cuatro hitos redactados como propuesta desde el concepto; cita, rasgos y complicación pendientes. No se utiliza la excepción de hitos ocultos. | 19–21, 28–29 |
| Drama | 5, sin intercambios excepcionales. | 28 |
| Equipo | Teléfono y útiles corrientes de trabajo propuestos; credenciales, accesos y permisos pendientes. No se concede arsenal o red de apoyo. | 63 |

Derivadas comprobadas: Aguante `3 + 6/2 = 6`; Resistencia `6 × 3 = 18`; Defensa `5 + máx(3,3) + 5 = 13`; Iniciativa `5 + 6/2 = 8`; Entereza `6 + 6/2 = 9`; Estabilidad Mental `9 × 3 = 27`; daño adicional cuerpo a cuerpo `⌊(3+3)/4⌋ = 1`, a distancia `⌊3/4⌋ = 0`; Degeneración `⌊(1+0)/5⌋ = 0`. Fuentes: manual físico 28–29 y 54. No hay armas ni ataques específicos asignados.

La extracción oficial coincide con la huella registrada; el PDF original del manual no está disponible para cotejo visual. Su SHA-256 declarado se conserva. La extracción pierde glifos de categorías: se han leído sus funciones textuales y se conserva la categoría en cada habilidad. Los ejemplos de Bibliotecario aparecen expresamente identificados en p. 26. No se ha usado una pantalla secundaria para establecer reglas.

## Grupo e integración pendiente

Se han contrastado los registros actuales de Alan, Isidora y Valeria Tuercas. La coincidencia profesional con Isidora permite colaborar o discrepar sobre la misma evidencia; no se cambia ninguno de los conceptos. Que compartan biblioteca, universidad o pasado sería una propuesta adicional, no un dato aportado. Bohdan no conoce automáticamente deudas, investigaciones ni proyectos privados ajenos.

Como función visible en el encargo del hotel, se propone que ayude a comprobar referencias y documentación. En privado puede observar qué busca el Coro y valorar la utilidad de la información para su misión. No se le ordena robar el Sillón ni se le atribuye conocimiento previo de sus propiedades. Su servicio tampoco recibe ese conocimiento automáticamente.

El [vínculo de grupo v1](../../vinculo-grupo-v1.md) sigue describiendo una propuesta para los tres personajes anteriores. Se conserva sin reescribir: Bohdan no se incorpora retroactivamente al trabajo del almacén. Su relación con Mara, el tiempo dentro del Coro y su encuentro con los otros quedan por acordar. La referencia de encargo y los tres registros consultados quedan identificados por ruta y hash en las dependencias.

## Revisión solicitada a Iván y Pedro

- Confirmar o revisar distribución, rasgos, cuatro hitos y cita.
- Aprobar o acotar la profesión nueva Análisis de inteligencia y la complicación Atrapado en su propia tapadera.
- Resolver Ocultismo 1 y su fuente: se propone conocimiento real, no simple folclore ni una consecuencia automática de infiltrarse. Si se desea desconocimiento total, revisar la distribución y la posible excepción del DJ antes de cerrar la ficha.
- Concretar equipo, permisos y contactos; el borrador no los concede por profesión o afiliación.
- Fijar país, servicio y límites morales cuando sea útil, sin deducirlos de la referencia a la KGB.
- Revisar los dos avisos del validador: pérdida de iconos en la extracción y revisión manual del equipo. No hay habilidades arcanas cuyos prerrequisitos comprobar en esta versión.

## Validación y documentos

[Validación local](validacion-v1.json): `valid_pending_game_master_review`, sin errores. Comprueba estructura, presupuestos y fórmulas; no certifica por sí sola todas las decisiones de juego. [Comprobación de la ficha](comprobacion-pdf-v1.json): valores del formulario y widgets, apariencias, cabecera, integridad de plantilla y revisión visual de la página completa. Poppler emite avisos de fuentes de sustitución de la plantilla; se ha comprobado la imagen renderizada y no se observan recortes, solapamientos ni pérdida de texto.

La [introducción para Pedro](introduccion-pedro-v1.md) procede de la lista permitida del generador. Contiene su secreto personal y está destinada solo a Pedro e Iván; se ha leído contra los secretos ajenos y de la aventura. El [dossier del DJ](dossier-dj-v1.md) es privado. La ficha editable es un borrador local de una página, con el icono editorial de Profesión también en la novena habilidad. No se realiza exportación a jugadores ni se modifica el guion, el canon, el Metamundo o la crónica.
