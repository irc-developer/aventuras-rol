# Decisiones de arquitectura

## ADR 001 Persistencia documental

**Estado:** adoptada. Markdown y JSON UTF-8 son los formatos canónicos. Los índices son derivados y regenerables. No se incorpora una base de datos de servicio.

## ADR 002 Autoridad de las reglas

**Estado:** adoptada. `gameboard-rules-engine` se consulta mediante su CLI real, con ámbito explícito. Esta pasarela no contiene operaciones de escritura del motor. El texto y el hash se revisan; una recuperación íntegra no sustituye la interpretación.

## ADR 003 Fuentes originales

**Estado:** adoptada. Un PDF autorizado se conserva byte por byte en almacenamiento local excluido de Git, se identifica por SHA-256 y nunca se reemplaza en una importación. La copia de respaldo debe verificarse por hash.

## ADR 004 Metamundo y tiempo

**Estado:** adoptada. Procedencia, estado editorial, naturaleza de la afirmación, conocimiento y ocurrencia son campos separados. Una intención aprobada no equivale a un suceso ocurrido.

## ADR 005 Entrega al jugador

**Estado:** adoptada con revisión manual. Solo se copian rutas permitidas en un lote nuevo. La detección automática de marcadores sensibles ayuda a revisar, pero no acredita por sí sola que un archivo no contenga secretos.

## ADR 006 Mundo de Cultos Innombrables

**Estado:** adoptada. Un mundo y una campaña principal sirven como inicio. La edición de las reglas sigue sin confirmar, el modo es `rol` y no se hereda mecánica de Hitos genérico.

## ADR 007 Integración narrativa colaborativa

**Estado:** adoptada. El Director orquesta un perfil documental dedicado a descubrir conexiones causales entre una aventura y la campaña. Se justifica una especialidad propia porque el enlace existente propone relaciones opcionales, pero no conduce la deliberación sobre motivaciones, conocimiento, consecuencias y organicidad. Dos skills cubren el flujo iterativo y su revisión cualitativa; el perfil reutiliza análisis de aventura, continuidad, desarrollo de personajes, Metamundo e investigación. Las discusiones persistentes van a una ficha versionable en la ruta de tarea. Se mantienen fuera del canon hasta una autorización y un flujo posteriores. Los perfiles siguen siendo guías para invocación, no agentes ejecutables instalados.
