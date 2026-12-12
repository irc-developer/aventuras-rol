"""Build the initial review record; never overwrite a reviewed character."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[5]
sys.path.insert(0, str(ROOT))
from tools.characters import blank_record


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if (BASE / "personaje.json").exists():
    raise SystemExit("Ya existe personaje.json; conservar la revisión anterior antes de editar.")
original = (BASE / "concepto-original.md").read_bytes()
snapshot = json.loads(subprocess.run(
    [sys.executable, "-X", "utf8", "-B", "tools/characters.py", "references"],
    cwd=ROOT, capture_output=True, encoding="utf-8", check=True,
).stdout)
write_json(BASE / "evidencia/referencias-vivas-v1.json", snapshot)
data = blank_record("pc-natalia-engineer", original.decode("utf-8").rstrip("\n"), {
    "filename": "concepto-original.md",
    "sha256": hashlib.sha256(original).hexdigest(),
    "type": "player_concept_relayed_and_combat_request_by_ivan",
    "received_on": "2026-12-09",
    "locator": "Petición inicial de Iván en este chat.",
    "preservation": "Mensaje íntegro en UTF-8; salto final editorial en el archivo.",
})
data["status"] = "gm_review"
data["player"] = "Natalia"
data["concept"].update({
    "summary": "Ingeniera demente",
    "explicit_requests": [
        "Natalia quiere una ingeniera demente.",
        "Iván pide que cubra la capacidad de combate que falta en el grupo.",
        "Crear la ficha y dejar el nombre sin asignar.",
        "Iván confirma en este chat que también pertenece al Coro de la Última Escena para la partida del hotel.",
    ],
    "interpretations": [
        "Ingeniera demente como inventora excéntrica, obsesiva y temeraria; lectura propuesta sin diagnóstico clínico.",
        "El combate debe ser una competencia efectiva junto con la ingeniería.",
        "La falta de nombre es una decisión expresa, no un dato que completar automáticamente.",
        "Pertenecer al Coro no determina rango, recursos, iniciación ni conocimientos concretos.",
    ],
    "new_proposals": [
        "Ingeniería mecánica como especialidad principal y electrónica como formación complementaria.",
        "Combatiente práctica con herramientas y entrenamiento de defensa personal previo.",
        "Fortaleza 5, Reflejos 6, Voluntad 3 e Intelecto 6; nueve habilidades por 40 puntos; Drama 5.",
        "Cuatro hitos, rasgos, cita y complicación pendientes de revisión con Natalia e Iván.",
        "Ocultismo 1 propuesto como lectura de notas con información verdadera; sin encuentro sobrenatural inventado ni poderes arcanos.",
        "Equipo cotidiano de taller, sin bonificaciones de prototipos ni arma de fuego concedida.",
    ],
    "clarification_questions": [
        "Revisar con Natalia la interpretación de demente, la especialidad mecánica y el origen del entrenamiento de combate.",
        "Validar hitos, complicación, alcance profesional y equipo con Iván.",
        "Acordar qué notas justifican Ocultismo 1 y qué sabe realmente; la pertenencia al Coro no lo decide.",
        "Concretar relación individual con el Coro y condiciones de participación en el encargo.",
    ],
})
data["narrative"].update({
    "name": None,
    "profession": "Ingeniera mecánica",
    "appearance": "Propuesta: ropa de trabajo con bolsillos llenos de piezas, manos manchadas de grasa y gafas protectoras sobre la cabeza. Edad y aspecto físico por decidir.",
    "public_background": "Borrador: se formó en ingeniería mecánica y pasó de mantener máquinas ajenas a fabricar prototipos propios. Lleva años entrenando defensa personal y adapta lo aprendido a espacios estrechos y objetos de taller. Habla de sus inventos con un entusiasmo que suele inquietar a sus compañeros. Pertenece a El Coro de la Última Escena y participará en la partida del hotel; el origen de esa relación sigue abierto.",
    "motivations": [
        "Propuesta: demostrar que una idea que los demás consideran absurda puede funcionar.",
        "Propuesta: conseguir piezas, tiempo y medios para terminar sus propios diseños.",
        "Propuesta: sacar a sus compañeros de los problemas con soluciones que pueda construir o ejecutar.",
    ],
    "personality": [
        "Propuesta: conversa con sus máquinas y explica sus fallos como si fueran manías personales.",
        "Propuesta: cuando algo se atasca, se remanga antes de admitir que no tiene solución.",
        "Propuesta: se entusiasma con una avería interesante, incluso en el peor momento.",
    ],
    "relationships": [
        "El Coro de la Última Escena es su culto confirmado; antigüedad y vínculos individuales por acordar.",
        "Propuesta opcional: una antigua colega aprecia su talento y desconfía de sus métodos; sin identidad ni favores asignados.",
    ],
    "fears": ["Propuesta: perder sus diseños antes de demostrar que pueden funcionar."],
    "roleplay_tips": [
        "Mira bisagras, mecanismos y apoyos mientras los demás miran la decoración.",
        "Haz un boceto rápido al explicar una idea y pregunta qué materiales hay a mano.",
        "Bajo presión, asegura una salida y se coloca entre la amenaza inmediata y quien necesita tiempo.",
        "Puede sugerir una prueba arriesgada; Natalia decide si la realiza y escucha los límites del grupo.",
        "Su entusiasmo permite bromas y decisiones difíciles; no obliga a poner al grupo en peligro.",
    ],
    "player_equipment": [
        "Propuesta para revisión del DJ: bolsa portátil con alicates, destornilladores, llave ajustable, cinta aislante, multímetro y pequeñas piezas de repuesto.",
        "Propuesta: teléfono, libreta de diseños, linterna, guantes y gafas de trabajo.",
        "Las herramientas funcionan como objetos corrientes. El DJ decide su clasificación si se usan para golpear; aún no tienen daño de arma asignado.",
        "Los inventos se resuelven según medios, tiempo y reglas; no proporcionan bonificaciones automáticas.",
    ],
    "player_text": [
        "BORRADOR v1 para revisión de Natalia e Iván. Nombre sin asignar por decisión de Iván.",
        "Culto confirmado: El Coro de la Última Escena. El resto del desarrollo es una propuesta.",
        "Combate 7 cubre ataques y defensa, con armas o sin ellas. El aspecto Pelea con herramientas destaca cuando utilizas una herramienta apropiada.",
        "Defensa 18; Iniciativa 9; Resistencia máxima 18; Estabilidad Mental máxima 18. Bonificación al daño: +3 cuerpo a cuerpo y +1 a distancia.",
        "Ocultismo 1 propone rudimentos auténticos; sus fuentes deben acordarse. Esta versión no incluye habilidades arcanas.",
    ],
    "pressure_notes": [
        "Respuesta propuesta: observar apoyos y salidas, contener la amenaza y dar tiempo a los demás.",
        "La curiosidad puede hacerla demorarse probando algo; se trata como complicación revisable, sin quitar decisiones a Natalia.",
        "Voluntad 3 es un valor normal: su capacidad de combate no garantiza aplomo ante lo desconocido.",
    ],
    "gm_only": [
        "Toda biografía nueva sigue propuesta; no consta diagnóstico, trauma ni exposición sobrenatural vivida.",
        "Ocultismo 1 es conocimiento verdadero según el manual p. 28; acordar la fuente antes de presentarlo como establecido.",
        "No dar acceso a talleres del Coro, financiación, arsenal ni prototipos sobrenaturales por afiliación.",
        "El aislamiento y la violencia previstos por el original hacen útiles la mecánica y el combate, pero no garantizan reparación ni victoria. No revela esos planes al personaje.",
        "Su combate alto amplía las opciones del grupo. No convierte el enfrentamiento directo contra todos los antagonistas en una solución segura o necesaria.",
        "No conceder protección por las gafas o guantes ni daño de arma por una herramienta sin resolver el caso concreto.",
        "Ingeniería mecánica: máquinas, mecanismos, materiales y planos. Electrónica de taller: circuitos corrientes e instrumentación básica; no implica hacking, telecomunicaciones avanzadas, medicina ni reconocimiento de artefactos.",
    ],
})
data["rules_engine"] = snapshot["rules_engine"]
used = {"manual-concept", "manual-characteristics", "manual-milestones", "manual-skills", "manual-skill-categories", "manual-quote_drama", "manual-derived", "manual-health", "manual-equipment"}
data["rules_references"] = [r for r in snapshot["references"] if r["id"] in used]
for rid, page, label, rule in [
    ("manual-skill-examples", 24, "Ejemplos de habilidades básicas", "skills"),
    ("manual-skill-functions", 25, "Funciones de las categorías y alcance del combate", "skills"),
    ("manual-engineer", 26, "Ingeniero: especificar especialidad", "skills"),
    ("manual-damage", 49, "Daño y armas", "equipment"),
]:
    ref = dict(data["rules_references"][0])
    ref.update(id=rid, page_pdf=page, label=label, rule=rule)
    data["rules_references"].append(ref)

basic_refs = ["manual-skills", "manual-skill-categories", "manual-skill-functions"]
skill_rows = [
    ("Mover maquinaria", "physical", 6, "Acondicionamiento y trabajo físico constantes; cubre la categoría física, con aspecto ligado al taller."),
    ("Pelea con herramientas", "combat", 7, "Competencia de combate prioritaria por petición de Iván. Entrenamiento previo propuesto; el nombre es un aspecto para el uso de herramientas apropiadas, no limita toda la categoría."),
    ("Entusiasmo contagioso", "interaction", 3, "Sabe transmitir una idea, pero convencer con tacto o negociar no es su especialidad."),
    ("Detectar desajustes", "perception", 6, "Atención entrenada a cambios, vibraciones y pequeños detalles; no diagnostica lo sobrenatural."),
    ("Disimular una chapuza", "subterfuge", 2, "Nociones para ocultar lo que ha estado haciendo; otras personas sostienen mejor un engaño."),
    ("Formación científica", "culture", 5, "Cultura general con aspecto científico; los usos especializados requieren la profesión pertinente."),
    ("Ingeniería mecánica", "profession", 7, "Núcleo técnico del concepto: diseñar, analizar y reparar mecanismos con medios y tiempo adecuados."),
    ("Notas sobre lo imposible", "occultism", 1, "Propuesta de rudimentos verdaderos aprendidos de documentos; contenido y procedencia por acordar, sin encuentros inventados."),
    ("Electrónica de taller", "profession", 3, "Formación complementaria en circuitos corrientes e instrumentación; no concede pericia informática avanzada."),
]
skills = []
for name, category, score, reason in skill_rows:
    refs = basic_refs.copy()
    if category == "profession":
        refs += ["manual-engineer", "manual-quote_drama"]
    if category == "occultism":
        refs += ["manual-quote_drama"]
    skills.append({"name": name, "category": category, "score": score, "narrative_reason": reason, "rule_refs": refs})
data["mechanics"].update({
    "characteristics": {"fortaleza": 5, "reflejos": 6, "voluntad": 3, "intelecto": 6},
    "characteristic_aspects": {"fortaleza": "Hecha al trabajo de taller", "reflejos": "Manos rápidas", "voluntad": "Se deja llevar por una idea", "intelecto": "Piensa en mecanismos"},
    "milestones": [
        "Se tituló en ingeniería mecánica y construyó su primer prototipo.",
        "Trabajó en mantenimiento industrial y aprendió a reparar con poco.",
        "Entrenó defensa personal durante años y la adaptó al entorno del taller.",
        "Dejó un puesto estable para desarrollar sus propios inventos.",
    ],
    "skills": skills,
    "quote": "Si se mueve, puedo arreglarlo. Si no, también.",
    "drama": 5,
    "complication": "No puede dejar un prototipo sin probar.",
    "derived": {"aguante": 6, "resistencia": 18, "defensa": 18, "iniciativa": 9, "entereza": 6, "estabilidad_mental": 18, "bonificacion_dano_distancia": 1, "bonificacion_dano_cuerpo_a_cuerpo": 3, "degeneracion": 0},
    "section_refs": {"characteristics": ["manual-characteristics"], "milestones": ["manual-milestones"], "skills": basic_refs + ["manual-engineer", "manual-quote_drama"], "quote_drama": ["manual-quote_drama"], "derived": ["manual-quote_drama", "manual-derived", "manual-health"], "equipment": ["manual-equipment", "manual-damage"]},
})
data["cult"] = {"id": "faction-coro-ultima-escena", "name": "El Coro de la Última Escena", "player_name": "El Coro de la Última Escena", "relationship": "Pertenencia confirmada por Iván; relación individual pendiente.", "campaign_decision": "Iván responde: Sí, también es del Coro. Confirmación limitada a esta pertenencia y la partida del hotel."}
data["adventure"] = {
    "id": "aventura-hotel-alvarez-honesto", "requirements": [],
    "fit_notes": ["Puede analizar mecanismos, proponer reparaciones y ayudar a mover obstáculos; cada uso depende de medios, tiempo y situación.", "Combate 7 cubre la carencia señalada por Iván sin fijar una estrategia o desenlace.", "No se concede conocimiento previo de los secretos del hotel ni de los planes de los antagonistas."],
    "reference_paths": ["sistemas/cultos-innombrables/fuentes/aventuras/hotel-alvarez-honesto/aventura.md"],
}
data["party"] = {
    "reference_ids": ["pc-alan", "pc-isidora"],
    "complementarity_notes": ["Comparación con las fichas actuales: Alan tiene Combate 2 e Isidora Combate 1; la ingeniera propone Combate 7, Forma física 6 y capacidades sobre máquinas."],
    "overlap_notes": ["Comparte formación científica con Alan, con especialidad mecánica frente a investigación biomédica. La coincidencia no exige cambiar ningún concepto."],
}
data["decisions"] = [
    {"id": "engineer-scope-v1", "status": "requested", "source": "Petición inicial de Iván", "decision": "Personaje de Natalia, ingeniera demente con capacidad de combate y sin nombre."},
    {"id": "engineer-cult-v1", "status": "approved", "source": "Respuesta de Iván a la pregunta de afiliación en este chat", "decision": "Miembro del Coro de la Última Escena para la partida del hotel; sin rango, recursos ni iniciación deducidos."},
    {"id": "engineer-build-v1", "status": "proposed", "source": "Desarrollo desde el concepto y reglas leídas", "decision": "Distribución, especialidad, rasgos, hitos, cita, complicación y equipo pendientes de revisión de Natalia e Iván."},
]
# Store paths relative to this character directory, with hashes for current inputs.
data["dependencies"] = [{"path": "concepto-original.md", "sha256": hashlib.sha256(original).hexdigest(), "kind": "concept"}]
for path, kind in [(BASE.parent / "pc-alan/personaje.json", "party_comparison"), (BASE.parent / "pc-isidora/personaje.json", "party_comparison"), (ROOT / data["adventure"]["reference_paths"][0], "adventure_context")]:
    data["dependencies"].append({"path": path.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "kind": kind})
data["source_review"] = {"primary": "Extracción oficial manual-es; páginas físicas indicadas en rules_references y recibos evidencia/.", "problems": ["El PDF original del manual no está disponible en el motor para cotejo visual; se conserva su hash declarado en cada recibo.", "La extracción pierde glifos de categorías: se han leído las funciones textuales y se conserva la categoría en cada habilidad.", "La tabla de profesiones extrae algunas etiquetas separadas de sus filas; se usa la indicación explícita de especializar al ingeniero y se somete el alcance al DJ."], "audience": "gm"}
write_json(BASE / "personaje.json", data)
print("Registro v1 creado.")
