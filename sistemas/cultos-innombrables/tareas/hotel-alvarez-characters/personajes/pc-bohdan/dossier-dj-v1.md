# Dossier privado del DJ — Bohdan

> PRIVADO: contiene secretos, decisiones pendientes y referencias internas.

Estado: `gm_review`

## Secretos y material reservado
- No dar por hecho que Mara, el Coro o los demás PJ conocen su infiltración; tampoco fijar cómo reaccionarán al descubrirla.
- No establecer que el servicio sabe de los Mitos, de las facciones del hotel o del Sillón. Su objetivo general no equivale a una orden operativa concreta.
- Conservar país, servicio, superiores, rutas de entrega y antigüedad en el Coro abiertos hasta concretarlos.
- La pertenencia aparente no concede iniciación, rango, arsenal, dinero, transporte, documentos ni éxitos de infiltración fuera del hecho confirmado.
- Análisis de inteligencia no sustituye habilidades de engaño, percepción, combate, informática, cerrajería, idiomas ni magia.
- El conocimiento sobrenatural de Ocultismo 1 es una propuesta material pendiente: si se rechaza, revisar la mecánica; no aprobar una excepción a 0 de forma implícita.
- El vínculo grupal v1 describe solo a Alan, Isidora y Valeria. Se conserva como propuesta histórica; no se inserta retroactivamente a Bohdan en el trabajo del almacén.

## Decisiones de creación
- {"id": "bohdan-concept-v1", "status": "received_player_statement", "source": "concepto-original.md", "decision": "Nombre, edad aproximada, origen amplio, tapadera, misión y actuación proporcionados por Pedro; asignación a Pedro por Iván."}
- {"id": "bohdan-infiltration-v1", "status": "confirmed_by_ivan", "date": "2026-12-10", "source": "decision-infiltracion-v1.md", "decision": "Infiltración en el Coro por su misión para la partida del hotel; sin extender aprobación a otras propuestas."}
- {"id": "bohdan-morality-v1", "status": "pending", "source": "concepto-original.md", "decision": "Neutral malo es una pregunta del jugador; límites morales pendientes, sin alineamiento mecánico añadido."}
- {"id": "bohdan-build-v1", "status": "proposed", "source": "Desarrollo desde el concepto y las referencias del manual leídas", "decision": "Distribución, rasgos, cuatro hitos, cita, complicación, equipo y Análisis de inteligencia pendientes de revisión."}
- {"id": "bohdan-occultism-v1", "status": "proposed_pending_answer", "source": "Manual físico p. 28 y ausencia de experiencia sobrenatural en el concepto", "decision": "Ocultismo 1 propone conocimiento verdadero mínimo, no confirmado; sin poderes. Revisar la distribución si no se acepta."}

## Notas de integración
- Propuesta de función visible: acompañar la recogida por su capacidad para comprobar referencias, documentación y procedencia, sin autenticar automáticamente un artefacto.
- Motivo privado propuesto: observar qué interesa al Coro y valorar si la información sirve a su misión, manteniendo el acceso.
- No fijar una orden de apropiarse del Sillón ni conocimiento previo de sus propiedades. La lealtad secreta abre decisiones futuras, no impone un desenlace.

## Concepto del jugador

Bibliotecario de doble vida

## Motivaciones
- Objetivo de Pedro: obtener objetos e información que contribuyan a su nación y repatriarlos.
- Confirmado por Iván: se ha infiltrado en el Coro por esa misión.
- Propuesta: mantener la confianza y el acceso que le da su identidad, incluso cuando sería más fácil mostrar su competencia real.

## Personalidad
- En la tapadera es alegre y patoso, tal como pide Pedro.
- Propuesta: en privado trabaja con paciencia, comprueba los datos y distingue lo observado de lo supuesto.
- La lealtad a su nación no determina si disfruta engañando, siente culpa o ha desarrollado afecto por sus compañeros.

## Relaciones
- El Coro de la Última Escena: infiltración confirmada; el culto no conoce automáticamente su misión.
- Isidora, Alan y Valeria Tuercas son los otros personajes preparados. No se establece todavía una relación anterior con ninguno.
- Una persona de enlace sería coherente como propuesta; identidad, autoridad, contacto y medios pendientes.

## Miedos
- Propuesta: que para cumplir una orden tenga que destruir una identidad y unas relaciones construidas durante años.

## Límites y conducta bajo presión
- La torpeza fingida puede ser una táctica; sostenerla cuando alguien necesita ayuda puede convertirse en un coste real.
- Ni la misión ni la complicación obligan automáticamente a traicionar, abandonar o atacar al grupo.

## Mecánica

```json
{
  "characteristics": {
    "fortaleza": 3,
    "reflejos": 5,
    "voluntad": 6,
    "intelecto": 6
  },
  "characteristic_aspects": {
    "fortaleza": "Complexión corriente",
    "reflejos": "Gestos calculados",
    "voluntad": "Paciencia para años",
    "intelecto": "Relaciona indicios"
  },
  "milestones": [
    "Se asentó aquí bajo la identidad de un bibliotecario.",
    "Ayudó a universitarios a localizar textos antiguos.",
    "Aprendió a convertir sus despistes fingidos en oportunidades.",
    "Se infiltró en el Coro por una misión para su nación."
  ],
  "hidden_milestones": [],
  "omitted_basic_categories": [],
  "skills": [
    {
      "name": "Mantenerse en forma",
      "category": "physical",
      "score": 3,
      "narrative_reason": "Preparación física discreta propuesta; no es un especialista atlético.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ]
    },
    {
      "name": "Defensa personal",
      "category": "combat",
      "score": 3,
      "narrative_reason": "Formación básica de agente propuesta; da opciones para defenderse sin convertirlo en un combatiente de élite.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ]
    },
    {
      "name": "Ganarse la confianza",
      "category": "interaction",
      "score": 5,
      "narrative_reason": "La amabilidad abre conversaciones y mantiene relaciones; engañar sobre su identidad corresponde a Subterfugio.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ]
    },
    {
      "name": "Atento a los detalles",
      "category": "perception",
      "score": 6,
      "narrative_reason": "Observar documentos, conductas y cambios es central para obtener información; no implica infalibilidad.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ]
    },
    {
      "name": "Torpeza fingida",
      "category": "subterfuge",
      "score": 7,
      "narrative_reason": "Especialidad central: ocultar intenciones y sostener la tapadera. El nombre es un aspecto y no limita los usos de la categoría.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ]
    },
    {
      "name": "Lector de historia",
      "category": "culture",
      "score": 4,
      "narrative_reason": "Cultura general con aspecto histórico; no implica idiomas antiguos ni conocimientos verdaderos de los Mitos.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ]
    },
    {
      "name": "Bibliotecario",
      "category": "profession",
      "score": 6,
      "narrative_reason": "Capacidad real para buscar referencias, manejar archivos y trabajar con fondos antiguos; permisos y lenguas concretos pendientes.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions",
        "manual-librarian"
      ]
    },
    {
      "name": "Lecturas de ocultismo",
      "category": "occultism",
      "score": 1,
      "narrative_reason": "Propuesta de rudimentos auténticos; fuente y contenido por acordar, sin inferirlos del culto o los textos antiguos.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions",
        "manual-professions"
      ]
    },
    {
      "name": "Análisis de inteligencia",
      "category": "profession",
      "score": 5,
      "narrative_reason": "Profesión propuesta para contrastar fuentes, evaluar la fiabilidad de información y redactar informes. No equivale a agente capaz de hacerlo todo.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions",
        "manual-professions"
      ]
    }
  ],
  "quote": "Perdón, creo que me he equivocado otra vez.",
  "drama": 5,
  "complication": "Atrapado en su propia tapadera.",
  "derived": {
    "aguante": 6,
    "resistencia": 18,
    "defensa": 13,
    "iniciativa": 8,
    "entereza": 9,
    "estabilidad_mental": 27,
    "bonificacion_dano_distancia": 0,
    "bonificacion_dano_cuerpo_a_cuerpo": 1,
    "degeneracion": 0
  },
  "section_refs": {
    "characteristics": [
      "manual-characteristics"
    ],
    "milestones": [
      "manual-milestones"
    ],
    "skills": [
      "manual-skills",
      "manual-skill-categories",
      "manual-skill-functions",
      "manual-librarian",
      "manual-professions"
    ],
    "quote_drama": [
      "manual-quote_drama"
    ],
    "derived": [
      "manual-quote_drama",
      "manual-derived",
      "manual-health"
    ],
    "equipment": [
      "manual-equipment"
    ]
  },
  "gm_approvals": []
}
```

## Evidencia

- Concepto y enfoque: `manual-es`, página PDF física 19, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Características y rasgos: `manual-es`, página PDF física 20, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Hitos: `manual-es`, página PDF física 21, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Habilidades: `manual-es`, página PDF física 22, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Cita y Drama: `manual-es`, página PDF física 28, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Puntuaciones derivadas y complicación: `manual-es`, página PDF física 29, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Resistencia: `manual-es`, página PDF física 54, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Equipo: `manual-es`, página PDF física 63, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Categorías básicas de habilidades: `manual-es`, página PDF física 23, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Funciones y límites de las categorías: `manual-es`, página PDF física 25, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Bibliotecario: archivos y búsqueda de información: `manual-es`, página PDF física 26, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Nuevas profesiones y conocimiento verdadero de Ocultismo: `manual-es`, página PDF física 28, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
