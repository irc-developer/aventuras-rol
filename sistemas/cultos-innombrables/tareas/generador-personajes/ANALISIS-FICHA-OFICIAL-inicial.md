> Informe inicial conservado por trazabilidad. Su limitación de descarga queda resuelta por el análisis actualizado.

# Análisis de la ficha oficial de personaje

## Alcance y fuentes

Perfil: Hitos / `cultos-innombrables` / edición `unknown` / modo `rol` / sin expansiones.

La editorial Nosolorol publica en la página del juego una descarga gratuita titulada «Hoja de personaje editable» y otro recurso titulado «Hoja de personaje y culto». La descarga individual aparece como un PDF de una página en el índice consultado. El manual recuperado por `gameboard-rules-engine` identifica la ficha al final del manual, página física PDF 284. La ficha y sus términos de uso se consultaron como fuente oficial; la página no especifica una licencia de reutilización.

La extracción textual de la página 284 del manual y la extracción del PDF de recurso describen nombre, concepto, culto, cita, características, habilidades, hitos, combate, salud, cordura y degeneración. El registro del manual conserva el SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`, con autoridad `oficial`, localizador `manual-es`, página física 284, ámbito correcto y motor en revisión `19da680577965fb9f61a50b0169446d28b691d1f` (manifiesto `73871c9d785f86a6e6211723cccd6d1d60539ecac4fe17b376909d184a73dfbb`). La procedencia y el mapeo completo se registran en [MAPEO-FICHA.json](MAPEO-FICHA.json).

## Revisión de ejemplos publicados

La sección de creación usa frases de concepto y cuatro hitos biográficos escritos como acontecimientos, no como listas de rasgos. Un ejemplo pregenerado en la página física 30, Simon Baudershire, presenta concepto («Independiente en el exilio»), una cita completa, cuatro hitos, cuatro características con rasgos descriptivos, habilidades con nombres y puntuaciones, derivadas, complicación, Drama y Degeneración. Los nombres de habilidades son cortos y evocadores; la hoja de ejemplo agrupa valores bajo «Salud y Cordura» y mantiene el vocabulario de la ficha. Es un ejemplo de representación, no una regla adicional.

El registro de la página 30 recuperado para este análisis contiene cinco habilidades básicas listadas explícitamente más cinco entradas adicionales, entre ellas dos arcanas. Esto evidencia que el formato impreso debe tolerar nombres y cantidades de habilidad sin asumir una fila fija por categoría. La plantilla local envía habilidades que exceden los renglones principales a una hoja de continuación. Los ejemplos no justifican valores por defecto para equipo, culto, estado actual, secuelas o trastornos.

## Hallazgos técnicos y límites de inspección

| Propiedad | Hallazgo | Evidencia y confianza |
| --- | --- | --- |
| Formato disponible | Descarga individual de una página; recurso compuesto de cuatro páginas con hojas de personaje y de culto | Página oficial de Nosolorol e índice de PDF. No se pudo cotejar visualmente el documento compuesto. |
| Orientación y tamaño | La miniatura editorial muestra una ficha vertical; tamaño físico exacto sin comprobar | Vista previa del recurso en la página editorial. No se extrajo `/MediaBox` del binario. |
| AcroForm/XFA | Sin determinar | La etiqueta «editable» no demuestra que sea AcroForm o XFA. El binario no estuvo accesible. |
| Gráficos, fuentes y raster | Sin determinar a nivel de PDF | La miniatura permite reconocer una hoja clara, con líneas, cajas e iconos; no permite inventariar objetos vectoriales, fuentes incrustadas ni imágenes. |
| Casillas, escalas y zonas de escritura | La extracción enumera escalas 1–12 en características, 1–15 en Resistencia/Estabilidad Mental, 1–10 en Degeneración, diez espacios de puntos dramáticos, nueve filas de habilidades, tres filas arcanas y nueve líneas de hitos | Extracción textual del recurso oficial. Las posiciones exactas no se pudieron medir. |
| Ejemplos cumplimentados | El manual contiene personajes pregenerados; se leyó el ejemplo de p. 30 | Fuente primaria `manual-es`, página física PDF 30, mismo hash que arriba. |
| Licencia | La página ofrece la descarga como recurso gratuito, pero no declara licencia de reutilización | No se copia ni redistribuye el PDF original ni su arte en este proyecto. |

El binario descargable no se pudo abrir desde la herramienta web ni desde el navegador del entorno; el endpoint editorial bloqueó la navegación y la conexión de ejecución denegó el acceso. Por ello no se afirma haber medido dimensiones, inspeccionado campos interactivos, renderizado o revisado visualmente el PDF oficial. Tampoco se presenta la plantilla generada aquí como reproducción pixel a pixel del arte oficial.

## Decisión de integración

La preferencia técnica es rellenar los campos AcroForm existentes y conservarlos editables. Si la hoja oficial no tiene campos utilizables, la segunda opción es superponer datos sobre el PDF en blanco. La editorial publica una versión editable, pero sin su binario ambas opciones siguen sin poder verificarse ni probarse. La reproducción fiel con geometría y arte propios tampoco puede validarse contra el original mientras falte el archivo.

Para no bloquear el generador se implementó en `tools/characters.py sheet-pdf`: una derivación funcional de bajo consumo de tinta que respeta la estructura y terminología extraídas, deja sin marcar los contadores de juego, y añade páginas de continuación si se superan las filas principales. La salida usa A4 como decisión técnica propia, no como medida atribuida al original. No incorpora ilustraciones, tipografías ni elementos gráficos del editor. El archivo queda marcado en metadatos como derivado.

Cuando Iván disponga de la descarga oficial local, podrá hacerse una revisión posterior para determinar formulario, página y geometría, sustituir la derivación por campos del original si son utilizables, y renderizar y comparar cada página. Este pendiente no altera el JSON canónico: todas las páginas generadas se vuelven a derivar de `personaje.json`.

## Campos y datos ausentes

`MAPEO-FICHA.json` documenta nombre, concepto, culto, cita, complicación, las cuatro características y rasgos, Drama, contador de puntos dramáticos, habilidades, arcanas, hitos, iniciativa, defensa, bonificaciones de daño, ataques, Aguante, Resistencia, secuelas, Entereza, Estabilidad Mental, trastornos, Degeneración y estado actual.

Quedan vacíos para escritura durante la partida: puntos dramáticos actuales, casillas de daño/estabilidad, secuelas, trastornos mentales y estado actual. No se introducen valores por inferencia. El modelo no registra armas con daño, defensa contra ataques a distancia por separado ni estados de sesión; el generador no rellena esos apartados. Oculta siempre `gm_only`, hitos ocultos, decisiones y notas de integración.

La ficha individual no tiene espacio para apariencia, edad, relaciones o trasfondo extendido. Estos datos se conservan en la vista narrativa de jugador derivada del modelo, sin reducirlos a textos ilegibles dentro de la hoja mecánica.

## Validación de la derivación

El comando `sheet-pdf` exige que la estructura y los cálculos acotados del JSON no tengan errores, pero informa/reconoce que el motor no certifica por sí solo prerrequisitos arcanos ni decisiones del DJ. Usa el presupuesto, las puntuaciones y las derivadas ya guardadas; no mantiene cifras paralelas ni inventa equipo. Se validan texto acentuado, conceptos largos, nombres largos, desbordamiento de filas y exclusión de secretos con un personaje completamente sintético. Las 19 pruebas de `tests/test_characters.py` pasan. El PDF A4 generado tiene tres páginas en este ejemplo (dos base y una de habilidades adicionales), se renderizó con Poppler y se revisó visualmente; el resultado es estático y no contiene campos AcroForm. Esta revisión solo acredita la salida derivada.

La derivación es monocroma y requiere menos tinta que una ficha con fondos decorativos; no se crea una edición «low ink» adicional porque la salida ya está en blanco y negro. La hoja oficial continúa siendo el formato de referencia solicitado, pendiente de inspección del archivo original.
