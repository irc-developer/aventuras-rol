# Dossier privado del DJ — Isidora

> PRIVADO: contiene secretos, decisiones pendientes y referencias internas.

Estado: `gm_review`

## Secretos y material reservado
- Uso exclusivo del DJ. No convertir la deuda en una trama de extorsión, violencia previa, trauma o adicción diagnosticada sin acuerdo.
- Propuesta para el encargo: Isidora puede pedir una remuneración o un adelanto. La compra del Sillón ya corre a cargo del Coro en S00; el pago a los PJ no está establecido.
- No hacer del Coro su acreedor ni afirmar que Mara la reclutó por sus deudas: son conexiones nuevas que no se han solicitado ni aprobado.
- La pertenencia confirmada al Coro no determina rango, recursos, iniciación ni conocimiento del Sillón, Elvira o los riesgos.
- Su competencia documental requiere fuentes y tiempo. No identifica automáticamente artefactos, conjuros o secretos del hotel.
- La aventura prevé violencia y aislamiento: su fragilidad invita a observar, cooperar, negociar y buscar una retirada. No se modifica la aventura ni se fijan desenlaces.
- Alan e Isidora tienen motivación económica y capacidades de investigación. Es una coincidencia válida: experimento biomédico frente a documentación, trato discreto y farol.
- Póker como Profesión adicional y la amplitud de Bibliotecaria requieren acuerdo del DJ; no certificarlos mediante la suma de puntos.

## Decisiones de creación
- {"id": "scope-01", "status": "confirmed_by_ivan", "date": "2026-12-07", "value": "Isidora, jugadora Paula, miembro del Coro para la partida del hotel.", "source": "Mensaje inicial y respuesta expresa de Iván en este chat."}
- {"id": "occultism-01", "status": "proposed_pending_answer", "value": "Ocultismo 1 por lecturas, sin poderes.", "reason": "Cubre la categoría básica sin introducir una excepción a 0; la pertenencia al culto no prueba estos conocimientos.", "rule_refs": ["manual-skills", "manual-skill-categories", "manual-quote_drama", "manual-derived"], "superseded_by": "arcane-approved-20261207"}
- {"id": "profession-poker", "status": "gm_review", "value": "Póker 4 como Profesión adicional.", "reason": "Separar técnica del juego de farol y observación; el manual deja nuevas profesiones al DJ.", "rule_refs": ["manual-skill-categories", "manual-skill-functions", "manual-professions"], "superseded_by": "arcane-approved-20261207"}
- {"id": "debt-details", "status": "pending", "value": "Importe, acreedores, vencimientos y límites sin fijar."}
- {"id": "attribute-fortaleza", "status": "proposed", "field": "mechanics.characteristics.fortaleza", "value": 3, "aspect": "Vida sedentaria", "reason": "Capacidad física ordinaria; no se presupone entrenamiento atlético.", "rule_refs": ["manual-characteristics"]}
- {"id": "attribute-reflejos", "status": "proposed", "field": "mechanics.characteristics.reflejos", "value": 4, "aspect": "Gestos medidos", "reason": "Coordinación algo superior a la media, sin atribuir a los naipes pericia de combate.", "rule_refs": ["manual-characteristics"]}
- {"id": "attribute-voluntad", "status": "proposed", "field": "mechanics.characteristics.voluntad", "value": 6, "aspect": "No mostrar el apuro", "reason": "Aplomo propuesto para sostener presión social. La deuda no implica una Voluntad baja.", "rule_refs": ["manual-characteristics"]}
- {"id": "attribute-intelecto", "status": "proposed", "field": "mechanics.characteristics.intelecto", "value": 7, "aspect": "Memoria de catálogo", "reason": "Memoria y capacidad de relacionar referencias como rasgo sobresaliente propuesto.", "rule_refs": ["manual-characteristics"]}
- {"id": "biography-01", "status": "proposed", "value": "Los cuatro hitos, cita y complicación de esta revisión son propuestas para Paula e Iván.", "rule_refs": ["manual-milestones", "manual-quote_drama", "manual-derived"]}
- {"id": "arcane-approved-20261207", "status": "approved_by_ivan", "date": "2026-12-07", "source": "Susorros y el Signo de Koh me gusta. Ponlos en su ficha y un resumen entendible de qué hace, ya que no van a tener más, en la zona  de arcano.", "scope": "Solo esta capacidad, redistribución y explicación; el resto del borrador conserva su estado.", "changes": {"add_arcana": {"name": "Susurros", "score": 1, "player_summary": "Introduce una idea simple en alguien que veas.\nDebe ser creíble; el objetivo puede resistirse."}, "reallocate_skill": {"name": "Póker", "from": 4, "to": 3}, "occultism": 1, "total_skill_points": 40, "degeneration": 0}, "rule_refs": ["manual-skills", "manual-skill-categories", "manual-skill-arcane", "manual-magic", "manual-arcane-options", "manual-arcane-use", "manual-arcane-resistance"], "predecessor": {"path": "personaje-v1.json", "sha256": "9e18799eb0be3fe934d0c7563b572d4c9b5ae2b6494cb0f468ac5a907de77708"}}

## Notas de integración
- Búsqueda documental, percepción y negociación permiten contribuir sin combatir.
- La necesidad de dinero puede motivar negociar un trabajo; no concede remuneración.
- Conocimiento previo del hotel y del objeto sin determinar; no se filtran secretos a las vistas públicas.

## Concepto del jugador

Bibliotecaria endeudada por el juego

## Motivaciones
- Conseguir dinero para saldar sus grandes deudas de juego (concepto de Paula).
- Propuesta: conservar su empleo y la vida cotidiana que le permite sostenerse.

## Personalidad
- Propuesta: escucha más de lo que cuenta y hace preguntas concretas.
- Propuesta: mantiene un tono educado incluso cuando necesita ganar tiempo.
- Propuesta: compara riesgos con calma, aunque la urgencia de pagar puede sesgar su decisión.

## Relaciones
- Deudas confirmadas; identidad, número y métodos de los acreedores pendientes.
- Propuesta opcional: una compañera de biblioteca confía en ella y desconoce su vida nocturna; sin identidad o ayuda establecidas.
- El Coro es su culto confirmado. El vínculo personal con Mara y su antigüedad quedan por concretar.

## Miedos
- Propuesta: que las deudas alcancen su trabajo y le hagan perder su ingreso estable.

## Mecánica

```json
{
  "characteristics": {
    "fortaleza": 3,
    "reflejos": 4,
    "voluntad": 6,
    "intelecto": 7
  },
  "characteristic_aspects": {
    "fortaleza": "Vida sedentaria",
    "reflejos": "Gestos medidos",
    "voluntad": "No mostrar el apuro",
    "intelecto": "Memoria de catálogo"
  },
  "milestones": [
    "Se formó como bibliotecaria y aprendió a rastrear referencias difíciles.",
    "Empezó a jugar al póker por las noches sin contarlo en el trabajo.",
    "Pidió dinero prestado para cubrir pérdidas y acabó con grandes deudas.",
    "Decidió buscar ingresos en negocios turbios para poder pagar."
  ],
  "hidden_milestones": [],
  "omitted_basic_categories": [],
  "skills": [
    {
      "name": "Cargar cajas de libros",
      "category": "physical",
      "score": 2,
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ],
      "narrative_reason": "Esfuerzo cotidiano; no es una atleta."
    },
    {
      "name": "Ponerse a cubierto",
      "category": "combat",
      "score": 1,
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ],
      "narrative_reason": "Rudimentos defensivos propuestos; la violencia es una debilidad."
    },
    {
      "name": "Negociar con educación",
      "category": "interaction",
      "score": 6,
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ],
      "narrative_reason": "Pedir información y acordar condiciones sin llamar la atención."
    },
    {
      "name": "Leer los rostros",
      "category": "perception",
      "score": 7,
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ],
      "narrative_reason": "Observación muy destacada propuesta a partir del póker; no equivale a leer mentes."
    },
    {
      "name": "Cara de póker",
      "category": "subterfuge",
      "score": 7,
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ],
      "narrative_reason": "Disimular intención y sostener un farol es su principal fortaleza propuesta."
    },
    {
      "name": "Ratón de biblioteca",
      "category": "culture",
      "score": 6,
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions"
      ],
      "narrative_reason": "Amplia cultura por lecturas; no sustituye conocimientos especializados ni Ocultismo."
    },
    {
      "name": "Bibliotecaria",
      "category": "profession",
      "score": 6,
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions",
        "manual-professions",
        "manual-librarian"
      ],
      "narrative_reason": "Localizar información, manejar catálogos y archivos e identificar referencias de obras."
    },
    {
      "name": "Lecturas ocultistas",
      "category": "occultism",
      "score": 1,
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions",
        "manual-quote_drama"
      ],
      "narrative_reason": "Ocultismo 1 conservado por Iván; el origen por lecturas sigue propuesto. La habilidad arcana se adquiere por separado."
    },
    {
      "name": "Póker",
      "category": "profession",
      "score": 3,
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-functions",
        "manual-professions"
      ],
      "narrative_reason": "Técnica de juego competente, separada del farol y de la percepción; no garantiza ganancias. Redistribución aprobada por Iván: un punto pasa a Susurros."
    },
    {
      "name": "Susurros",
      "category": "arcana",
      "score": 1,
      "player_summary": "Introduce una idea simple en alguien que veas.\nDebe ser creíble; el objetivo puede resistirse.",
      "narrative_reason": "Herramienta inicial aprobada por Iván para aportar opciones sin centrarse en combatir; adquisición narrativa pendiente de concretar.",
      "rule_refs": [
        "manual-skills",
        "manual-skill-categories",
        "manual-skill-arcane",
        "manual-magic",
        "manual-arcane-options",
        "manual-arcane-use",
        "manual-arcane-resistance"
      ]
    }
  ],
  "quote": "Solo necesito recuperar lo mío.",
  "drama": 5,
  "complication": "Deudas de juego que su sueldo no puede cubrir.",
  "derived": {
    "aguante": 6,
    "resistencia": 18,
    "defensa": 11,
    "iniciativa": 7,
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
      "manual-professions",
      "manual-librarian",
      "manual-skill-arcane",
      "manual-magic",
      "manual-arcane-options",
      "manual-arcane-use",
      "manual-arcane-resistance"
    ],
    "quote_drama": [
      "manual-quote_drama"
    ],
    "derived": [
      "manual-quote_drama",
      "manual-derived",
      "manual-health"
    ]
  },
  "gm_approvals": [
    {
      "decision": "arcane_skill",
      "approved": true,
      "approved_by": "Iván",
      "date": "2026-12-07",
      "scope": "Susurros 1; Póker 4 a 3; resumen público en la zona arcana.",
      "reason": "Petición expresa de incorporar la opción propuesta a la ficha.",
      "source": "Susorros y el Signo de Koh me gusta. Ponlos en su ficha y un resumen entendible de qué hace, ya que no van a tener más, en la zona  de arcano."
    }
  ]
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
- Funciones de las categorías: `manual-es`, página PDF física 25, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Profesiones nuevas y Ocultismo: `manual-es`, página PDF física 28, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Bibliotecario: ejemplos de usos: `manual-es`, página PDF física 26, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Ejemplos de habilidades: `manual-es`, página PDF física 24, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Magia y habilidades arcanas: `manual-es`, página PDF física 186, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Habilidades arcanas: `manual-es`, página PDF física 28, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Susurros y Signo de Koth: `manual-es`, página PDF física 194, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Usos menores e intermedios y coste mental: `manual-es`, página PDF física 187, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Resistencia a habilidades arcanas: `manual-es`, página PDF física 189, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
- Duelos de poderes: `manual-es`, página PDF física 190, SHA-256 `0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519`.
