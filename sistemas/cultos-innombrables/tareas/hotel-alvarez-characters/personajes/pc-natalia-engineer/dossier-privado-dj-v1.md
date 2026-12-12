# Dossier privado del DJ — pc-natalia-engineer

> PRIVADO: contiene secretos, decisiones pendientes y referencias internas.

Estado: `gm_review`

## Secretos y material reservado
- Toda biografía nueva sigue propuesta; no consta diagnóstico, trauma ni exposición sobrenatural vivida.
- Ocultismo 1 es conocimiento verdadero según el manual p. 28; acordar la fuente antes de presentarlo como establecido.
- No dar acceso a talleres del Coro, financiación, arsenal ni prototipos sobrenaturales por afiliación.
- El aislamiento y la violencia previstos por el original hacen útiles la mecánica y el combate, pero no garantizan reparación ni victoria. No revela esos planes al personaje.
- Su combate alto amplía las opciones del grupo. No convierte el enfrentamiento directo contra todos los antagonistas en una solución segura o necesaria.
- No conceder protección por las gafas o guantes ni daño de arma por una herramienta sin resolver el caso concreto.
- Ingeniería mecánica: máquinas, mecanismos, materiales y planos. Electrónica de taller: circuitos corrientes e instrumentación básica; no implica hacking, telecomunicaciones avanzadas, medicina ni reconocimiento de artefactos.

## Decisiones de creación
- {"id": "engineer-scope-v1", "status": "requested", "source": "Petición inicial de Iván", "decision": "Personaje de Natalia, ingeniera demente con capacidad de combate y sin nombre."}
- {"id": "engineer-cult-v1", "status": "approved", "source": "Respuesta de Iván a la pregunta de afiliación en este chat", "decision": "Miembro del Coro de la Última Escena para la partida del hotel; sin rango, recursos ni iniciación deducidos."}
- {"id": "engineer-build-v1", "status": "proposed", "source": "Desarrollo desde el concepto y reglas leídas", "decision": "Distribución, especialidad, rasgos, hitos, cita, complicación y equipo pendientes de revisión de Natalia e Iván."}

## Notas de integración
- Puede analizar mecanismos, proponer reparaciones y ayudar a mover obstáculos; cada uso depende de medios, tiempo y situación.
- Combate 7 cubre la carencia señalada por Iván sin fijar una estrategia o desenlace.
- No se concede conocimiento previo de los secretos del hotel ni de los planes de los antagonistas.

## Concepto del jugador

Ingeniera demente

## Motivaciones
- Propuesta: demostrar que una idea que los demás consideran absurda puede funcionar.
- Propuesta: conseguir piezas, tiempo y medios para terminar sus propios diseños.
- Propuesta: sacar a sus compañeros de los problemas con soluciones que pueda construir o ejecutar.

## Personalidad
- Propuesta: conversa con sus máquinas y explica sus fallos como si fueran manías personales.
- Propuesta: cuando algo se atasca, se remanga antes de admitir que no tiene solución.
- Propuesta: se entusiasma con una avería interesante, incluso en el peor momento.

## Relaciones
- El Coro de la Última Escena es su culto confirmado; antigüedad y vínculos individuales por acordar.
- Propuesta opcional: una antigua colega aprecia su talento y desconfía de sus métodos; sin identidad ni favores asignados.

## Miedos
- Propuesta: perder sus diseños antes de demostrar que pueden funcionar.

## Límites y conducta bajo presión
- Respuesta propuesta: observar apoyos y salidas, contener la amenaza y dar tiempo a los demás.
- La curiosidad puede hacerla demorarse probando algo; se trata como complicación revisable, sin quitar decisiones a Natalia.
- Voluntad 3 es un valor normal: su capacidad de combate no garantiza aplomo ante lo desconocido.

## Mecánica

```json
{
  "characteristics": {
    "fortaleza": 5,
    "reflejos": 6,
    "voluntad": 3,
    "intelecto": 6
  },
  "characteristic_aspects": {
    "fortaleza": "Hecha al trabajo de taller",
    "reflejos": "Manos rápidas",
    "voluntad": "Se deja llevar por una idea",
    "intelecto": "Piensa en mecanismos"
  },
  "milestones": [
    "Se tituló en ingeniería mecánica y construyó su primer prototipo.",
    "Trabajó en mantenimiento industrial y aprendió a reparar con poco.",
    "Entrenó defensa personal durante años y la adaptó al entorno del taller.",
    "Dejó un puesto estable para desarrollar sus propios inventos."
  ],
  "hidden_milestones": [],
  "omitted_basic_categories": [],
  "skills": [
    {
      "name": "Mover maquinaria",
      "category": "physical",
      "score": 6,
      "narrative_reason": "Acondicionamiento y trabajo físico constantes; cubre la categoría física, con aspecto ligado al taller.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ]
    },
    {
      "name": "Pelea con herramientas",
      "category": "combat",
      "score": 7,
      "narrative_reason": "Competencia de combate prioritaria por petición de Iván. Entrenamiento previo propuesto; el nombre es un aspecto para el uso de herramientas apropiadas, no limita toda la categoría.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ]
    },
    {
      "name": "Entusiasmo contagioso",
      "category": "interaction",
      "score": 3,
      "narrative_reason": "Sabe transmitir una idea, pero convencer con tacto o negociar no es su especialidad.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ]
    },
    {
      "name": "Detectar desajustes",
      "category": "perception",
      "score": 6,
      "narrative_reason": "Atención entrenada a cambios, vibraciones y pequeños detalles; no diagnostica lo sobrenatural.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ]
    },
    {
      "name": "Disimular una chapuza",
      "category": "subterfuge",
      "score": 2,
      "narrative_reason": "Nociones para ocultar lo que ha estado haciendo; otras personas sostienen mejor un engaño.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ]
    },
    {
      "name": "Formación científica",
      "category": "culture",
      "score": 5,
      "narrative_reason": "Cultura general con aspecto científico; los usos especializados requieren la profesión pertinente.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ]
    },
    {
      "name": "Ingeniería mecánica",
      "category": "profession",
      "score": 7,
      "narrative_reason": "Núcleo técnico del concepto: diseñar, analizar y reparar mecanismos con medios y tiempo adecuados.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions",
        "manual-engineer",
        "manual-quote_drama"
      ]
    },
    {
      "name": "Notas sobre lo imposible",
      "category": "occultism",
      "score": 1,
      "narrative_reason": "Propuesta de rudimentos verdaderos aprendidos de documentos; contenido y procedencia por acordar, sin encuentros inventados.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions",
        "manual-quote_drama"
      ]
    },
    {
      "name": "Electrónica de taller",
      "category": "profession",
      "score": 3,
      "narrative_reason": "Formación complementaria en circuitos corrientes e instrumentación; no concede pericia informática avanzada.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions",
        "manual-engineer",
        "manual-quote_drama"
      ]
    }
  ],
  "quote": "Si se mueve, puedo arreglarlo. Si no, también.",
  "drama": 5,
  "complication": "No puede dejar un prototipo sin probar.",
  "derived": {
    "aguante": 6,
    "resistencia": 18,
    "defensa": 18,
    "iniciativa": 9,
    "entereza": 6,
    "estabilidad_mental": 18,
    "bonificacion_dano_distancia": 1,
    "bonificacion_dano_cuerpo_a_cuerpo": 3,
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
      "manual-engineer",
      "manual-quote_drama"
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
      "manual-equipment",
      "manual-damage"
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
- Ejemplos de habilidades básicas: `manual-es`, página PDF física 24, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Funciones de las categorías y alcance del combate: `manual-es`, página PDF física 25, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Ingeniero: especificar especialidad: `manual-es`, página PDF física 26, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Daño y armas: `manual-es`, página PDF física 49, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
