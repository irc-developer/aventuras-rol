# Validación mecánica y límites

## Evidencia consultada

- **Autoridad:** manual oficial de *Cultos Innombrables*, fuente local del motor `manual-es`.
- **Ámbito:** sistema `cultos-innombrables`; Hitos; edición `unknown`; modo `rol`; expansiones `[]`.
- **Consulta:** `python -B tools/rpg.py rules status`, `rules search "creación de cultos atributos hitos recursos influencia conocimiento tamaño" --limit 5` y lecturas acotadas con `rules read --source manual-es --page 168/169/171`.
- **Integridad:** SHA-256 de extracción/manifest `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`; original declarado por el manifiesto `0ca069db72c486921327b78adcee3b55fa9aae509f43ca8a27cc695cdc96edc9`. Revisión local del motor `23e83815432384c53e9ed2e85d5fb0369061836c`; manifiesto SHA-256 `73871c9d785f86a6e6211723cccd6d1d60539ecac4fe17b376909d184a73dfbb`.
- **Localizador:** manual, pp. físicas/PDF 168–171 para la ficha y aplicación del culto; pp. 19–29 para creación de personajes; pp. 186–196 y 226–227 para magia y degeneración referidas por la ficha.
- **Limitación:** el motor devuelve texto extraído con cita e integridad coincidentes; el PDF original no está disponible allí para cotejo visual. Integridad de hash no demuestra aplicación semántica.

## Hallazgos

| Elemento | Comprobación | Estado |
|---|---|---|
| Ficha de Coro: atributos 5/5/5/3 | Suman 18; la ficha dice que emplea el presupuesto y seis hitos de un culto veterano. Los atributos y aspectos tienen marco publicado en pp. 168–171. | Aritmética coherente con la ficha; valores siguen siendo `gm-suggestion`, no mecánica aprobada |
| Ficha de Mara: características 1/5/6/8 | Suman 20, como la propia ficha afirma. | Suma correcta; personaje no aprobado |
| Habilidades de Mara | Valores 2, 1, 8, 6, 7, 3, 5, 4 y 4 suman 40, como afirma la ficha. | Suma correcta; no verifica semánticamente nombres, cobertura o uso |
| Habilidad arcana `Poner a prueba la máscara` | Se declara creación para la campaña. Su capacidad narrativa concreta no está definida ni respaldada por una regla citada. | Mecánica propia sin validación; mantener propuesta, no corregir o aplicar |
| Puntuaciones derivadas de Mara y degeneración inicial | Recalculé la aritmética usando las fórmulas transcritas en la propia ficha y su referencia a creación de personajes. Aguante 4, Resistencia 12, Defensa 12 (desprevenida 9), Iniciativa 9, bonificaciones al daño 0/0, Entereza 10, Estabilidad Mental 30 y Degeneración inicial sugerida 1 coinciden con los resultados anotados. | Aritmética coherente; la habilidad arcana y la aplicación de reglas siguen sin validación semántica completa |
| Sillón del Diablo | Pertenece a la aventura publicada. Su funcionamiento y coste no se atribuyen al culto ni a una regla nueva. | Referencia separada: *Una noche en el hotel Álvarez-Honesto*, Rol Gratis Vol. 1, pp. 20–23; extracción actual, páginas PDF 1–4 |
| Reglas de *Habitación 311* | El módulo del Coro conserva el ámbito de la aventura como desconocido y la fuente PDF no está disponible. | Sin validación mecánica; no inferir Hitos por parecido ni por el vínculo narrativo |
| Chat de Selene (2023) | No propone ficha, atributos, rituales ni regla propia. | Sin mecánica personalizada localizada |

No se localizaron reglas caseras aprobadas por Iván. Las cifras de Mara y el Coro son propuestas del archivo, y el texto de 2026 prohíbe tratarlas como fichas canónicas. No se hicieron correcciones silenciosas.
