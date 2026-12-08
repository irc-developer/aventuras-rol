# Integración directa de la ficha oficial

El 5 de diciembre de 2026 se recuperó la descarga oficial con acceso de red autorizado. Este resultado sustituye la decisión provisional recogida en [el análisis inicial](ANALISIS-FICHA-OFICIAL-inicial.md).

## Fuente y construcción

La descarga «Hoja de personaje editable» de [Nosolorol](https://www.nosolorol.com/cultos-innombrables/cultos-innombrables-papel) es un PDF de una página, 609,449 × 779,528 puntos (215 × 275 mm), orientación vertical, sin cifrado. Contiene AcroForm y 226 widgets. No contiene XFA. El original se conserva inmutable en `fuentes/hoja-oficial.pdf`; su hash, localizador físico y los rectángulos exactos de cada campo están en [PROVENIENCIA.json](fuentes/PROVENIENCIA.json).

La inspección visual confirma el diseño y las áreas de escritura. Se conservan íntegramente el contenido gráfico y los recursos de la página: no se vuelven a dibujar el logotipo, las líneas, los iconos, las escalas ni los encabezados. El motor de reglas continúa siendo una dependencia externa de solo lectura y mantiene la autoridad mecánica documentada en el informe inicial y el mapeo.

## Método implementado

`sheet-pdf` rellena los campos originales mediante `pypdf`, conserva su edición y regenera sus apariencias. El original contiene enlaces `/Parent` a grupos sin nombre, aunque las raíces y las anotaciones son exactamente los mismos 226 widgets. La copia de salida normaliza esos enlaces tras comprobar identidades y nombres únicos; no se reconstruye el árbol a ciegas. El hash de la plantilla se comprueba antes de generar.

El orden de las primeras ocho habilidades sigue las categorías del modelo; una habilidad adicional ocupa la novena fila. Desde la corrección del 7 de diciembre de 2026, esa fila recibe el icono editorial de su categoría mediante una copia gráfica recortada de la plantilla, sin importar widgets. Las arcanas disponen de tres filas. Los hitos pueden ocupar varias líneas originales. Cuando un campo no cabe a un mínimo de siete puntos se indica «Ver anexo» y se conserva completo en una continuación. Las habilidades adicionales que pasan al anexo identifican su categoría. Ningún texto se descarta para encajarlo.

La Degeneración derivada se marca en su casilla. Los contadores de daño y puntos dramáticos actuales, ataques sin perfil mecánico, secuelas, trastornos, estado actual y defensa DES. se dejan vacíos. Los secretos del DJ y hitos ocultos quedan excluidos. La ficha no tiene una casilla numérica para los máximos de Resistencia/Estabilidad mental del modelo; no se añaden sobre otras áreas.

La antigua derivación sigue disponible como función explícita `derivative_character_sheet_pdf`, pero deja de ser la salida de `sheet-pdf`. Se conserva su ejemplo anterior como antecedente de la tarea.

## Validación

Pasan las 20 pruebas de `tests/test_characters.py`. La prueba del original comprueba la conservación de sus operaciones gráficas, tamaño de página, rectángulos originales de cabecera, 226 campos, valores, categoría del icono añadido, exclusión de secretos, anexo y hash de la fuente sin cambios. El propio generador reabre la salida y comprueba `/V` en el árbol y en los widgets, además de la presencia de `/AP /N`.

En la revisión del 5 de diciembre se renderizaron las dos páginas de la muestra sintética, se bajaron los campos de cabecera y se sintetizó la complicación. La indicación posterior de Iván, del 7 de diciembre a partir de Alan, sustituye aquel desplazamiento: Nombre, Concepto, Culto y Cita conservan ahora su posición original sobre las líneas. La v1 de Alan se conserva y la v2 incorpora el culto y el icono de Profesión de su habilidad adicional. El PDF sigue siendo un borrador pendiente de revisión del DJ; la validación aritmética no certifica requisitos arcanos ni equipo. Véase [el registro de ajustes](AJUSTES-FICHA.md).
