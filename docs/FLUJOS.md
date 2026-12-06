# Flujos de trabajo

## Descubrir una integración narrativa

El Director activa `arquitecto-integracion-narrativa` cuando Iván quiere explorar por qué una organización, la Metatrama o los protagonistas tendrían una relación causal con una aventura. La skill principal recupera contexto con `continuidad`, `analizar-aventura`, `desarrollar-personaje` y `vincular-aventuras`, según la pregunta. La validación enfocada de una conexión usa `validar-organicidad-narrativa`; la revisión completa de una aventura sigue usando `validar-calidad`.

Trabaja de forma iterativa: comprende, descubre, explora, delibera y consolida solo tras la decisión de Iván. Puede concluir que no se necesita conexión. Mantén `integracion-narrativa.md`, basada en `plantillas/integracion-narrativa.md`, en `sistemas/<sistema>/tareas/<tarea>/`. Al retomarla, lee primero la ficha y conserva las hipótesis descartadas y el alcance exacto de las decisiones. La ficha y las propuestas permanecen fuera del canon. Reescribir la aventura o registrar una actualización del Metamundo requiere autorización específica y su propio flujo.

La evaluación de comportamiento es cualitativa y no automatiza decisiones creativas. Usa los escenarios ficticios de `tests/narrative-integration-cases.md` como pruebas de aceptación; el perfil es una guía documental, no un agente ejecutable instalado.

## Incorporar aventura

`python -B tools/rpg.py sources import archivo.pdf --system cultos-innombrables --kind adventure --adventure id --title nombre` registra el original por hash y crea una extracción por página. El original y el extraído se guardan fuera del seguimiento Git. Cada página comienza sin revisión; complete cobertura y revisión visual donde la tipografía, tablas o iconos importen. La edición que falta queda como `unknown`.

Los documentos de preparación enlazan página física PDF y página impresa cuando la publicación la muestra. Escriba el análisis como resumen propio; no copie pasajes extensos. Distinga lo que dice la aventura de sus interpretaciones y cambios propuestos.

## Consultar reglas

`python -B tools/rpg.py rules status`, `inspect`, `search consulta` y `read --page N`. El puente fija Cultos Innombrables, edición desconocida, modo rol y sin expansiones. No incorpora Hitos genérico. Si el motor no responde, distinga fallo operativo de evidencia insuficiente; siga `docs/RECUPERACION.md`.

## Preparar y auditar

Estructure escenas por situación, objetivos y opciones; modele pistas y revelaciones en JSON. Compruebe rutas de acceso, alternativas y consecuencias. `python -B tools/rpg.py audit` comprueba hashes, cobertura, IDs y afirmaciones. Este chequeo no determina calidad narrativa ni descarta secretos de imágenes.

## Registrar una sesión

Escriba notas originales en `sesiones/<id>/notes.md`. `python -B tools/rpg.py session process sesiones/<id>` deja un borrador de crónica y un archivo de propuestas vacío. El Director prepara un lote explícito, lo revisa y usa `world propose` y `world approve` tras la aprobación aplicable.

## Entregar recursos

Use inventario y fichas de recursos con origen, propósito, hash, permisos y público. Exporte rutas Markdown explícitas con `export players`; inspeccione el lote completo visualmente y sus vínculos antes de compartirlo. No tome el inventario del DJ como lista pública.
