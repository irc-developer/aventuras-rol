# Ajustes de la muestra oficial

Revisión solicitada por Iván el 5 de diciembre de 2026. Afecta al adaptador y al personaje sintético de prueba; no modifica un personaje en juego.

- Corrección de posición: el formulario oficial situaba los widgets de Nombre, Concepto, Culto y Cita por encima de sus etiquetas. La salida ajusta sus rectángulos a las zonas inferiores de escritura, manteniendo el arte y la plantilla fuente inmutables. Coordenadas PDF: Nombre y=713,5–727,5; Concepto y Culto y=687–700; Cita y=663,8–674,6.
- Complicación anterior: «No abandona una investigación cuando alguien le pide que deje de hacer preguntas».
- Complicación sintetizada, autorizada por Iván: «Sigue investigando aunque le pidan que pare». Se conserva en `ejemplos/personaje-sintetico.json`, desde donde se deriva el PDF.
- El concepto extenso y una habilidad adicional siguen en el anexo. La complicación cabe en la línea original y deja de aparecer en el anexo.

Las coordenadas de la fuente permanecen registradas en `fuentes/PROVENIENCIA.json`; las correcciones anteriores pertenecen solo a la copia de salida. Los hashes de esa revisión del personaje, plantilla y PDF se conservan en `ejemplos/validacion-ficha-oficial.json`.

## Corrección a partir de Alan — 7 de diciembre de 2026

Iván pide que los valores de Nombre, Concepto y Cita estén sobre las líneas, completar el culto y representar la categoría de «Análisis de datos». Esta instrucción sustituye el ajuste de posición del 5 de diciembre; el registro anterior se conserva como historial.

- El adaptador deja de bajar los widgets de cabecera. Nombre, Concepto, Culto y Cita mantienen los rectángulos originales de la plantilla, que ya los sitúan sobre las líneas.
- Las pertenencias acordadas se recuperan del contexto y se escriben en el JSON antes de generar la ficha. Para Alan se completa «El Coro de la Última Escena», sin aplicar cambios al canon ni añadir rango, recursos o iniciación.
- La novena fila reutiliza el icono editorial de la categoría de su habilidad. «Análisis de datos» recibe el de Profesión. La copia gráfica no añade widgets ni modifica la plantilla.
- La skill `crear-personaje` incorpora estas comprobaciones y la revisión visual de cada página. La ficha de Alan se regenera como v2, conservando v1.
