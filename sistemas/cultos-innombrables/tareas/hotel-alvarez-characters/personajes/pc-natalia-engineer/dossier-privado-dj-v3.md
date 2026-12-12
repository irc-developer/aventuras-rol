# Dossier privado del DJ — Valeria Tuercas

> PRIVADO: contiene secretos, decisiones pendientes y referencias internas.

Estado: `gm_review`

## Secretos y material reservado
- Iván pidió horror más oscuro. Esta revisión propone alienación corporal, convicción invasiva y amenaza de despersonalización; no diagnostica un trastorno real ni explica la violencia mediante uno.
- No se establece que haya mutilado, operado o matado a nadie. Los cuadernos son inquietantes por lo que proponen y por su progresión, no prueba de crímenes pasados.
- El tic es una percepción propuesta del personaje. Su origen se mantiene indeterminado: no introducir una criatura, implante, dios o revelación verdadera sin otro acuerdo.
- La Corrección es un proyecto personal inconcluso. No la conviertas en artefacto del Coro ni en solución mecánica disponible.
- Separar los diagramas de Ocultismo 1 de los despieces obsesivos. Solo el conocimiento documentado y acordado es verdadero; el resto no resuelve misterios ni identifica seres.
- Interpretación de baja intensidad: planos, silencios y vocabulario. Intensidad mayor: tentación de corregir su propio cuerpo y dificultad para reconocer a sus compañeros como personas. No fijar una lesión o un acto sin elección de Natalia.
- No constan límites concretos de Natalia o de la mesa para horror corporal. La propuesta permite dejar los detalles físicos fuera de escena y pausar o cambiar de intensidad cuando lo pidan.
- La complicación puede causar una demora, que revele sus dibujos o que insista en una intervención inoportuna. No obliga a atacar a un PJ ni anula la decisión de retirarse.
- Se conserva la aportación de combate del grupo y las restricciones de equipo de v1. No se revela información privada del hotel ni se actualiza canon.

## Decisiones de creación
- {"id": "engineer-scope-v1", "status": "requested", "source": "Petición inicial de Iván", "decision": "Personaje de Natalia, ingeniera demente con capacidad de combate y sin nombre.", "name_decision_superseded_by": "engineer-name-v3"}
- {"id": "engineer-cult-v1", "status": "approved", "source": "Respuesta de Iván a la pregunta de afiliación en este chat", "decision": "Miembro del Coro de la Última Escena para la partida del hotel; sin rango, recursos ni iniciación deducidos."}
- {"id": "engineer-build-v1", "status": "proposed", "source": "Desarrollo desde el concepto y reglas leídas", "decision": "Distribución, especialidad, rasgos, hitos, cita, complicación y equipo pendientes de revisión de Natalia e Iván.", "superseded_by": "engineer-horror-v2"}
- {"id": "engineer-horror-v2", "status": "proposed", "source": "correccion-original-v2.md: petición expresa de Iván de intensificar el horror", "decision": "Sustituir el retrato excéntrico por una obsesión invasiva de reparación corporal; reformular texto y aspectos sin redistribuir puntos ni conceder poderes, heridas, crímenes o hechos de campaña."}
- {"id": "engineer-name-v3", "status": "approved", "source": "nombre-confirmado-v3.md: petición expresa de Iván en este chat", "decision": "Asignar y guardar el nombre Valeria Tuercas. Se conserva el identificador pc-natalia-engineer; esta aprobación no cambia el estado de las demás propuestas."}

## Notas de integración
- Puede analizar mecanismos, proponer reparaciones y ayudar a mover obstáculos; cada uso depende de medios, tiempo y situación.
- Combate 7 cubre la carencia señalada por Iván sin fijar una estrategia o desenlace.
- No se concede conocimiento previo de los secretos del hotel ni de los planes de los antagonistas.

## Concepto del jugador

Ingeniera demente

## Motivaciones
- Propuesta: localizar y acallar el tic antes de que su propio cuerpo le resulte completamente ajeno.
- Propuesta: terminar La Corrección para demostrar que el sufrimiento puede eliminarse sustituyendo lo que falla.
- Propuesta: conservar a sus compañeros tal como son, aunque su obsesión insiste en mostrarle cómo podrían funcionar mejor.

## Personalidad
- Propuesta: explica cosas atroces con un tono bajo, paciente y casi consolador.
- Propuesta: evita palabras como herida o mutilación y habla de desgaste, ajustes y sustituciones.
- Propuesta: cuando una persona se mueve, estudia el mecanismo; cuando permanece inmóvil, espera que algo vuelva a ponerse en marcha.
- Propuesta: a veces dice «eso no debería moverse así» y tarda demasiado en aclarar a qué se refiere.

## Relaciones
- El Coro de la Última Escena es su culto confirmado; no se atribuye al Coro el origen ni la aprobación de La Corrección.
- Propuesta: sus compañeros son personas a las que quiere conservar y a quienes todavía escucha cuando le piden que deje las herramientas.
- Propuesta opcional: una antigua colega dejó de visitarla después de encontrar su propio despiece entre los planos; sin nombre, denuncia ni consecuencias fijadas.

## Miedos
- Propuesta: que el tic sea el sonido de algo que está aprendiendo a moverse dentro de ella.
- Propuesta: descubrir que también ha empezado a considerar sustituible aquello que hace reconocible a una persona.
- Propuesta: sentir alivio, en lugar de horror, la primera vez que alguien le pida que lo repare.

## Límites y conducta bajo presión
- Cuanto más dolor hay alrededor, más persuasiva le resulta la idea de que todo podría resolverse mediante una corrección mecánica.
- Puede contener una amenaza con competencia y después necesitar que alguien le recuerde que ya ha terminado.
- Puede apartarse, guardar una herramienta o pedir compañía para resistirse; ni sus emociones ni una agresión se deciden automáticamente por la etiqueta de locura.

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
    "fortaleza": "No suelta hasta que cede",
    "reflejos": "Precisión de instrumental",
    "voluntad": "El ruido no la deja pensar",
    "intelecto": "Todo tiene un despiece"
  },
  "milestones": [
    "Se tituló en ingeniería y reparó maquinaria industrial durante años.",
    "Entrenó defensa personal hasta ejecutar los golpes sin vacilar.",
    "Empezó a dibujar despieces de personas entre sus planos de máquinas.",
    "Dejó su empleo para trabajar a solas en un proyecto: La Corrección."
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
      "name": "Golpear las articulaciones",
      "category": "combat",
      "score": 7,
      "narrative_reason": "Combate 7 conservado. Busca apoyos y articulaciones con entrenamiento práctico; no concede pericia médica ni incapacitación automática.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ]
    },
    {
      "name": "Hablar sin inmutarse",
      "category": "interaction",
      "score": 3,
      "narrative_reason": "Interacción 3 conservada: expresión serena y perturbadora. No impone miedo ni concede una capacidad sobrenatural.",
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
      "name": "Ocultar lo que está haciendo",
      "category": "subterfuge",
      "score": 2,
      "narrative_reason": "Subterfugio 2 conservado: intenta esconder sus cuadernos y preparativos, pero no es una buena mentirosa.",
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
      "name": "Diagramas de lo imposible",
      "category": "occultism",
      "score": 1,
      "narrative_reason": "Ocultismo 1 conservado: rudimentos verdaderos de una fuente documental por acordar. Su convicción sobre cuerpos y máquinas no se convierte en verdad por este nombre.",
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
  "quote": "No te muevas. Todavía puedo arreglarte.",
  "drama": 5,
  "complication": "Ve averías donde los demás ven personas.",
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
