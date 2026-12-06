# Habitación 311

Este módulo contiene la capa derivada de preparación y co-dirección de la aventura. La fuente no se copia ni se modifica: está registrada como `habitacion-311-rn165-ebook` y su Markdown curado vive en [`output/habitacion-311-rn165-ebook/Habitacion-311.md`](../../output/habitacion-311-rn165-ebook/Habitacion-311.md).

El módulo conserva `system: unknown`, `edition: unknown` y `source_set: unknown` porque esos valores no constan en el registro de la aventura. La relación explícita de la fuente con *Cultos Innombrables* no autoriza por sí sola a asignar un sistema o edición distintos.

## Estado de la co-dirección

Se ha aplicado la lectura global, el perfilado de escenas, el flujo de pistas, los perfiles de NPC y localizaciones, la auditoría de agencia, ritmo y continuidad, la preparación de improvisación y las sugerencias opcionales para el DJ. El lote queda `needs-review` porque la fuente mantiene tres páginas sin texto extraíble y sus elementos visuales no han sido validados semánticamente.

## Capas

- `source/`: referencias a la fuente inmutable.
- `analysis/`: índices y auditorías derivadas del Co-Director.
- `scenes/`, `npcs/`, `locations/`, `clues/`: perfiles jugables trazables.
- `overview/metatrama.md`: adaptación opcional que vincula el culto de los PJ con Mara y el Coro.
- `preparation/`: referencia rápida, ayudas de DJ y `TABLE CANON`.
- `preparation/music/`: Biblia y registro musicales; los perfiles por escena se crean sólo bajo demanda.
- `graphs/`: relaciones derivadas; los frontmatter siguen siendo la representación primaria.
