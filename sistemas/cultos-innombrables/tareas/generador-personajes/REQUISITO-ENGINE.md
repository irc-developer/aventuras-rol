# Requisito separado para gameboard-rules-engine

**Estado:** propuesta de trabajo independiente. No aplicada al repositorio externo.

El adaptador del motor disponible durante la inspección solo ofrece `games status`, `sources inspect`, `rules search` y `sources read`. No hay contrato de creación de personajes, catálogo estructurado de opciones, cálculo de derivadas ni validador de fichas.

## Trabajo propuesto

Agregar al motor un perfil de solo lectura y versionado para `cultos-innombrables` / edición `unknown` / modo `rol`, sin expansiones, que exponga:

1. Reglas de creación estructuradas con fuente, autoridad, página física, hash e incertidumbres; incluidos presupuestos, límites, categorías, excepciones, prerrequisitos, habilidades arcanas, culto y equipo.
2. Funciones puras/versionadas para calcular valores derivados desde una ficha serializada.
3. Validación de estructura, presupuestos, prerrequisitos y valores derivados con diagnósticos que señalen regla y localizador.
4. Estado de cobertura explícito: sin cotejo visual o sin resolver discrepancias, informar `review_required`, nunca una validez total.
5. Pruebas aisladas para asignaciones límite, 0 autorizado, drama ajustado, categorías ausentes, arcanas/Degeneración, redondeo, campos derivados, integridad/hash y cualquier discrepancia de la pantalla frente al manual.

## Criterios de aceptación

- No se importa mecánica de Hitos genérico ni de otra edición o expansión.
- Toda regla serializada enlaza a evidencia oficial del conjunto Cultos.
- Una falla o ausencia de evidencia se informa como insuficiencia operativa/de evidencia, no como permiso para inferir.
- Las derivadas reproducen las fórmulas del manual de Cultos y sus pruebas declaran fuente y página.
- El motor no escribe registros de personajes del proyecto consumidor.
- El contrato se documenta y se prueba desde una instalación externa sin exponer sus rutas privadas.
