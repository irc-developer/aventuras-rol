# Regenerar sobre la ficha oficial

El JSON del personaje es la fuente de valores. `sheet-pdf` rellena el PDF oficial editable conservado en `fuentes/hoja-oficial.pdf`. Requiere `pypdf` y `reportlab` (disponibles en el runtime de documentos de Codex).

```powershell
python -B -m tools.characters validate <personaje.json> --report <validacion.json>
python -B -m tools.characters sheet-pdf <personaje.json> --output <ficha.pdf>
```

Añade `--replace` para reemplazar una salida revisada. La plantilla es inmutable y se comprueba su SHA-256. No sustituyas la plantilla por una nueva edición sin revisar el adaptador y el mapeo.

La salida conserva los campos editables. Nombre, Concepto, Culto y Cita utilizan los rectángulos originales, sobre sus líneas; la corrección del 7 de diciembre de 2026 sustituye el desplazamiento inferior anterior. Rellena el nombre público del culto desde el registro cuando esté acordado. La novena fila de habilidades recibe el icono editorial de su categoría, copiado como contenido gráfico de la plantilla sin duplicar widgets. Añade un anexo solo si los textos o habilidades no caben en la página original. Los campos que necesitan más espacio indican «Ver anexo». Las zonas de seguimiento durante la partida quedan libres. Nunca se exportan secretos del DJ ni hitos ocultos.

Las nuevas salidas eliminan en memoria el JavaScript de formato y pulsaciones heredado de la plantilla antes de copiarla. Esto conserva los campos editables y sus valores, pero prescinde de esas validaciones automáticas que algunos visores pueden señalar como contenido activo. La plantilla original permanece inmutable. El resultado registra cuántas entradas de acciones se retiraron; comprobar también que la salida no contenga JavaScript ni adjuntos incrustados. No atribuir un aviso de descarga a una causa concreta sin observarlo.

Después de generar, reabre el PDF y comprueba valores, rectángulos de cabecera, widgets y apariencias. Renderiza cada página e inspecciona las líneas de cabecera, el culto y el icono de la habilidad adicional. El anexo debe identificar también la categoría de las habilidades que no caben en la hoja. Conserva la plantilla inmutable y las entregas anteriores al crear una revisión nueva.

Si el personaje tiene una única habilidad arcana, su campo opcional `player_summary` puede ocupar las dos líneas arcanas restantes, a 8 puntos y sin puntuaciones adicionales. Es un texto público, separado del motivo narrativo privado de la elección. También aparece en la introducción de jugador. Si el resumen no cabe o hay varias arcanas, se incluye en el anexo; nunca se elimina texto silenciosamente ni se usa contenido reservado del DJ como descripción.

Ejemplo: `ejemplos/personaje-sintetico.json` → `ejemplos/ficha-oficial-cumplimentada.pdf`. La versión anterior `ficha-sintetica.pdf` es la derivación provisional y se conserva como antecedente. Consulta [el análisis actualizado](ANALISIS-FICHA-OFICIAL.md) y [el mapeo](MAPEO-FICHA.json).
