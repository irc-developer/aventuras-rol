# Alan — revisión v2 de la ficha y del flujo

7 de diciembre de 2026. Borrador para Iván como DJ; la v1 queda conservada.

## Correcciones solicitadas

- Nombre, Concepto, Culto y Cita vuelven a sus rectángulos originales, sobre las líneas de la plantilla oficial.
- El culto se completa como **El Coro de la Última Escena**, ID `faction-coro-ultima-escena`, recuperado de la preparación vigente y de la petición de Iván de completar ese campo. No se asignan rango, recursos, iniciación ni relaciones personales.
- «Análisis de datos» conserva su categoría de Profesión y recibe el mismo icono editorial que la habilidad profesional de la séptima fila. El adaptador copia solo su zona gráfica, sin duplicar campos.

La skill `crear-personaje` incorpora la recuperación del culto desde el contexto autorizado, la colocación sobre las líneas y el icono de categoría para habilidades adicionales. El generador y sus instrucciones de regeneración aplican estos criterios a siguientes fichas. El anexo identifica la categoría cuando contiene habilidades adicionales.

## Comprobaciones

La skill supera `quick_validate.py`. Pasan las 20 pruebas de `tests.test_characters`, incluida la conservación del arte original, los rectángulos de cabecera y el formulario editable. La validación de Alan sigue sin errores; las características y toda la mecánica son idénticas a v1.

El PDF tiene una página y 226 campos y widgets únicos. Tras reabrirlo, coinciden valores y apariencias; los cuatro rectángulos de cabecera son los originales. Se ha inspeccionado la página renderizada con Poppler: cabecera sobre las líneas, culto legible completo e icono de Profesión visible junto a «Análisis de datos», sin recortes ni solapamientos. La plantilla mantiene su SHA-256. Los avisos de sustitución de fuentes de Poppler no produjeron defectos visibles.

La introducción incluye el nombre público del culto y no contiene secretos del hotel, texto privado del DJ ni enlaces a su dossier. La revisión no es una exportación final al jugador. El resto de avisos y decisiones de creación de v1 siguen pendientes: hitos, origen documental del ocultismo, complicación, alcance profesional y equipo. La indicación de completar el culto no aprueba el resto del borrador.

## Archivos

- [Ficha editable v2](ficha-alan-v2.pdf).
- [Introducción del jugador v2, borrador](introduccion-jugador-v2.md).
- [Dossier privado del DJ v2](dossier-dj-v2.md).
- [Registro vigente](personaje.json) y [snapshot de la v1](personaje-v1.json).
- [Validación v2](validacion-v2.json) y [recibo de integridad v2](entrega-v2.json).

La [revisión v1](revision-v1.md) y sus archivos se conservan como antecedentes. Su hash del registro corresponde ahora al snapshot `personaje-v1.json`; la fuente de verdad vigente continúa siendo `personaje.json`. No se modifica la fuente del jugador ni se aplica canon, historia consolidada o publicación.
