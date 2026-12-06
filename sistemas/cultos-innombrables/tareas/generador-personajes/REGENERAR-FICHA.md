# Regenerar sobre la ficha oficial

El JSON del personaje es la fuente de valores. `sheet-pdf` rellena el PDF oficial editable conservado en `fuentes/hoja-oficial.pdf`. Requiere `pypdf` y `reportlab` (disponibles en el runtime de documentos de Codex).

```powershell
python -B -m tools.characters validate <personaje.json> --report <validacion.json>
python -B -m tools.characters sheet-pdf <personaje.json> --output <ficha.pdf>
```

Añade `--replace` para reemplazar una salida revisada. La plantilla es inmutable y se comprueba su SHA-256. No sustituyas la plantilla por una nueva edición sin revisar el adaptador y el mapeo.

La salida conserva los campos editables. Añade un anexo solo si los textos o habilidades no caben en la página original. Los campos que necesitan más espacio indican «Ver anexo». Las zonas de seguimiento durante la partida quedan libres. Nunca se exportan secretos del DJ ni hitos ocultos.

Ejemplo: `ejemplos/personaje-sintetico.json` → `ejemplos/ficha-oficial-cumplimentada.pdf`. La versión anterior `ficha-sintetica.pdf` es la derivación provisional y se conserva como antecedente. Consulta [el análisis actualizado](ANALISIS-FICHA-OFICIAL.md) y [el mapeo](MAPEO-FICHA.json).
