"""Revise Bohdan's combat focus and family milestone; retain the first draft."""
from pathlib import Path
import hashlib
import json

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[5]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


record = BASE / "personaje.json"
previous = BASE / "personaje-v1.json"
data = json.loads(record.read_text(encoding="utf-8"))
if previous.exists() or data["context"]["revision"] != 1:
    raise SystemExit("La revisión v2 ya existe o el registro no está en v1.")
snapshot = json.loads((BASE / "evidencia/referencias-vivas-v2.json").read_text(encoding="utf-8"))
assert snapshot["status"] == "ok"
assert snapshot["rules_engine"]["source_sha256"] == data["rules_engine"]["source_sha256"]
previous.write_bytes(record.read_bytes())
data["context"].update(revision=2, approval_state="Iván pide agente de la KGB, segundo combatiente con disparo y vínculo familiar en Rusia. Distribución y detalles familiares desarrollados para revisión.")
data["concept"]["explicit_requests"] += [
    "Iván identifica a Bohdan como agente de la KGB y pide que sepa disparar y sea otro combatiente del grupo.",
    "Iván pide añadir un hito relacionado con su familia en Rusia; texto literal en cambio-original-v2.md.",
]
data["concept"]["interpretations"] = [
    x if not x.startswith("Europa del este") else "KGB pasa a ser la denominación de su servicio en la ficción por indicación de Iván. Familia en Rusia confirmada como ámbito del desarrollo; no se deducen ciudad natal, idiomas ni historia familiar concreta."
    for x in data["concept"]["interpretations"]
]
data["concept"]["new_proposals"] = [
    "Segundo combatiente con especialidad en tiro con pistola, conservando el trabajo de archivo y su tapadera alegre y patosa.",
    "Fortaleza 4, Reflejos 6, Voluntad 5 e Intelecto 5; nueve habilidades por 40 puntos; Drama 5.",
    "Tiro con pistola 7 sustituye Defensa personal 3 como habilidad básica de Combate; cubre también otros usos de combate, con su aspecto específico al usar pistola.",
    "Análisis de inteligencia 3 sigue como profesión adicional limitada a contrastar fuentes, evaluar información y preparar informes.",
    "Ocultismo 1 conserva su estado propuesto y la fuente pendiente; sin habilidades arcanas.",
    "Hito familiar propuesto: antes de partir prometió a su hermana en Rusia que volvería. Se integra entre los cuatro hitos; no añade trauma ni dependencia económica.",
    "Revisión de los hitos para recoger formación de tiro, familia, tapadera e infiltración; cita y complicación conservadas como propuestas.",
    "Pistola corriente como propuesta de equipo para el DJ; modelo y disponibilidad aún sin establecer.",
]
data["concept"]["clarification_questions"] = [
    "Concretar qué entiende por contribuir a su nación, quién valora los hallazgos y los detalles operativos de su servicio.",
    "Revisar el detalle propuesto de la hermana y la promesa de regreso; nombre, ciudad y conocimiento de su doble vida abiertos.",
    "Acordar límites morales y el conflicto entre órdenes, tapadera y compañeros; neutral malo sigue sin cerrar.",
    "Ocultismo 1 y su fuente siguen pendientes; la petición de disparo y familia no los confirma.",
    "Revisar el reparto v2, Análisis de inteligencia 3, los cuatro hitos, complicación y equipo propuesto.",
    "Acordar acceso y antigüedad en el Coro, contacto operativo y vías de entrega; no hay una red de apoyo asignada.",
]
n = data["narrative"]
n["origin"] = "Europa del este; familia en Rusia. Lugar de nacimiento por concretar."
n["appearance"] = "Unos 35 años, procedente de Europa del este y con familia en Rusia. Conserva la sonrisa fácil y los gestos aparatosos de su tapadera; la torpeza es fingida. Aspecto físico y acento por decidir."
n["motivations"] += ["Propuesta familiar: volver a ver a su hermana en Rusia y cumplir la promesa que le hizo antes de partir."]
n["personality"] += ["Propuesta de contraste: al entrar en combate abandona los gestos torpes y actúa con la precisión de su entrenamiento de tiro."]
n["relationships"] += ["Familia en Rusia por petición de Iván. Desarrollo propuesto: una hermana a la que prometió regresar; nombre, ciudad, edad y conocimiento de su misión sin fijar."]
n["roleplay_tips"] += [
    "Tiro con pistola 7 permite combatir con armas y sin ellas; el aspecto destaca al usar pistola. El nombre no limita toda la categoría a disparar.",
    "Puede asumir un papel activo en un enfrentamiento junto a Valeria; Pedro decide cuándo arriesgar la tapadera y cómo intervenir.",
    "La promesa a su hermana aporta un motivo para regresar, no una orden de huir ni un rehén automático para el DJ.",
]
n["player_equipment"][-1] = "Propuesta para revisión del DJ: una pistola corriente, sin accesorios especiales. Modelo, disponibilidad y daño del arma pendientes; no se asignan documentos falsos, material de espionaje ni financiación."
n["player_text"][1] = "La infiltración está confirmada; Iván pide especialidad de disparo, papel de segundo combatiente y vínculo familiar en Rusia. Las puntuaciones y el detalle de la hermana son desarrollo para revisión."
n["player_text"] += [
    "Reparto v2: Tiro con pistola 7, Forma física 4 y Reflejos 6. Defensa 18, Iniciativa 8, Resistencia 18 y Estabilidad Mental 21; daño adicional +2 cuerpo a cuerpo y +1 a distancia.",
    "Hito familiar propuesto: Antes de partir, prometió a su hermana en Rusia que volvería.",
    "El papel de combatiente describe su capacidad en el grupo; no introduce una clase nueva ni poderes adicionales.",
]
n["gm_only"] = [
    x.replace("Conservar país, servicio, superiores, rutas de entrega y antigüedad en el Coro abiertos hasta concretarlos.", "KGB es la denominación fijada por Iván para el servicio en esta ficción. Superiores, contacto operativo, rutas de entrega y antigüedad en el Coro siguen abiertos.")
    for x in n["gm_only"]
]
n["gm_only"] += [
    "La familia en Rusia es el ámbito solicitado; la hermana y la promesa concreta son propuesta nueva. No presuponer parentesco con agentes, amenazas, cautiverio, deudas o conocimiento de los Mitos.",
    "El combate alto sigue la petición expresa de Iván; no le otorga conocimiento de los planes del hotel ni elimina el riesgo de enfrentarse a sus amenazas.",
]
n["pressure_notes"] += ["Propuesta: la precisión de su tiro puede salvar una situación y dejar a sus compañeros preguntándose qué parte del bibliotecario conocen realmente."]
m = data["mechanics"]
m["characteristics"] = {"fortaleza": 4, "reflejos": 6, "voluntad": 5, "intelecto": 5}
m["characteristic_aspects"] = {"fortaleza": "Entrenamiento constante", "reflejos": "Pulso firme", "voluntad": "Paciencia para años", "intelecto": "Relaciona indicios"}
m["milestones"] = [
    "Se formó en tiro con pistola como agente de la KGB.",
    "Antes de partir, prometió a su hermana en Rusia que volvería.",
    "Se asentó aquí bajo la identidad de un bibliotecario.",
    "Se infiltró en el Coro por una misión para su nación.",
]
updates = {
    "physical": (4, "Acondicionamiento de agente reforzado para el papel de segundo combatiente; no representa torpeza real."),
    "combat": (7, "Especialidad de tiro pedida por Iván. Competencia alta para actuar como segundo combatiente; cubre la categoría general y ofrece el aspecto específico con pistola."),
    "interaction": (4, "Capacidad social profesional conservada, con un punto reasignado al entrenamiento de combate."),
    "perception": (5, "Observación destacada, con un punto reasignado para reforzar el combate."),
    "subterfuge": (6, "Sostiene una tapadera convincente; un punto pasa al papel de combatiente."),
}
for skill in m["skills"]:
    if skill["category"] in updates:
        skill["score"], skill["narrative_reason"] = updates[skill["category"]]
    if skill["category"] == "combat":
        skill["name"] = "Tiro con pistola"
    if skill["name"] == "Análisis de inteligencia":
        skill["score"] = 3
        skill["narrative_reason"] = "Profesión adicional de alcance acotado: contrastar fuentes, valorar información y redactar informes. Dos puntos pasan a la formación física y de combate."
m["derived"] = {"aguante": 6, "resistencia": 18, "defensa": 18, "iniciativa": 8, "entereza": 7, "estabilidad_mental": 21, "bonificacion_dano_distancia": 1, "bonificacion_dano_cuerpo_a_cuerpo": 2, "degeneracion": 0}
data["rules_engine"] = snapshot["rules_engine"]
for ref in data["rules_references"]:
    ref["engine_revision"] = snapshot["rules_engine"]["revision"]
    ref["manifest_sha256"] = snapshot["rules_engine"]["manifest_sha256"]
data["party"]["complementarity_notes"] += ["Iván pide un segundo combatiente: Bohdan propone Combate 7 con aspecto de pistola; Valeria conserva Combate 7 con aspecto Golpear las articulaciones. Se diferencia su estilo sin cambiar la ficha de Valeria."]
for decision in data["decisions"]:
    if decision["id"] == "bohdan-build-v1":
        decision["status"] = "superseded"
        decision["superseded_by"] = "bohdan-combat-family-v2"
data["decisions"] += [{
    "id": "bohdan-combat-family-v2", "status": "requested_by_ivan", "date": "2026-12-10",
    "source": "cambio-original-v2.md", "request": "Agente de la KGB, disparo, otro combatiente y hito familiar en Rusia.",
    "implementation_status": "draft_for_review", "changes": {
        "combat": {"from": {"name": "Defensa personal", "score": 3}, "to": {"name": "Tiro con pistola", "score": 7}},
        "characteristics": m["characteristics"], "skill_budget": 40,
        "milestones": m["milestones"], "milestone_count": 4,
        "family_detail": "Hermana en Rusia y promesa de regreso: desarrollo propuesto desde la petición de Iván.",
    }, "rule_refs": ["manual-characteristics", "manual-milestones", "manual-skills", "manual-skill-categories", "manual-skill-functions", "manual-quote_drama", "manual-derived", "manual-health"],
    "predecessor": {"path": "personaje-v1.json", "sha256": sha(previous)},
}]
data["source_review"]["problems"] = [x for x in data["source_review"]["problems"] if not x.startswith("No se ha hecho investigación histórica")]
data["source_review"]["problems"] += ["KGB se registra según la indicación de Iván para la ficción; no se ha hecho una investigación histórica ni se introducen datos sobre una organización real."]
new_paths = [previous, BASE / "cambio-original-v2.md", BASE / "actualizar-registro-v2.py", BASE / "evidencia/referencias-vivas-v2.json"]
data["dependencies"] += [{"path": p.relative_to(ROOT).as_posix(), "sha256": sha(p)} for p in new_paths]
data["document_revisions"] += [{"revision": 2, "date": "2026-12-10", "status": "gm_review", "predecessor": "personaje-v1.json", "audience": "Pedro e Iván; borrador privado", "outputs": ["introduccion-pedro-v2.md", "dossier-dj-v2.md", "revision-v2.md", "validacion-v2.json", "ficha-bohdan-v2.pdf"], "note": "Reorientación de combate y familia solicitada por Iván; original y documentos v1 conservados. No confirma Ocultismo ni cambia el canon."}]
write_json(record, data)
print("Bohdan v2: Tiro con pistola 7; cuatro hitos con formación y familia; presupuestos conservados.")
