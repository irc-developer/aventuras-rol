# Modelo del Metamundo

El mundo y la campaña se guardan separadamente por sistema y ámbito. Las entidades tienen IDs estables; las aventuras enlazan IDs sin duplicar la definición. El mundo inicial de Cultos es una base para poblar solo cuando Iván confirme continuidad.

Cada afirmación usa `plantillas/afirmacion.json`. `provenance` identifica su origen; `editorial_status` refleja si sigue pendiente, se aprobó o se descartó; `nature` expresa si es un hecho objetivo, una creencia, un rumor, un secreto, una hipótesis o una intención; `occurrence_status` especifica si algo ocurrió. Conserva alcance de rama, fechas, perspectiva, conocedores y localizadores. La afirmación «planea robar el artefacto» no implica «lo robó».

Una afirmación de hecho ocurrido exige referencia a su sesión. Un secreto describe quién lo conoce y desde cuándo. Perspectivas incompatibles coexisten hasta que haya evidencia o una decisión de mesa. La cronología y el estado resumido serán vistas derivadas que enlazan los registros fuente.

`python -B tools/rpg.py world propose lote.json --id cambio-01` registra una propuesta. `world approve --id cambio-01` aplica cada afirmación del lote y conserva la propuesta aprobada como rastro. Antes de ejecutarlo, presenta a Iván el contenido exacto del lote y verifica que autorizó su alcance. `world validate` comprueba IDs, estado editorial y anclaje de eventos a sesiones. Para deshacer una resolución, crea corrección o sustitución enlazada: no borres la historia anterior.
