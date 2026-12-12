"""Build Bohdan's review draft from preserved testimony and verified receipts."""
from pathlib import Path
import hashlib
import json
import sys

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[5]
sys.path.insert(0, str(ROOT))
from tools.characters import blank_record


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if (BASE / "personaje.json").exists():
    raise SystemExit("Ya existe el registro: conservar la revisión anterior antes de editar.")
snapshot = json.loads((BASE / "evidencia/referencias-vivas-v1.json").read_text(encoding="utf-8"))
assert snapshot["status"] == "ok"
for page in [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 54, 63]:
    receipt = json.loads((BASE / f"evidencia/manual-es-p{page}.json").read_text(encoding="utf-8"))
    evidence = receipt["evidence"]
    assert receipt["status"] == "evidence_retrieved" and evidence["citation_verified"]
    assert evidence["authority"] == "oficial" and evidence["source_id"] == "manual-es"
    assert evidence["sha256"] == snapshot["rules_engine"]["source_sha256"]
    assert evidence["locator"]["page_pdf"] == page and evidence["locator"]["next_offset"] is None
    assert evidence["requested_context"] == {"edition": "unknown", "mode": "rol", "expansions": []}

original = (BASE / "concepto-original.md").read_text(encoding="utf-8")
data = blank_record("pc-bohdan", original, {
    "filename": "concepto-original.md", "sha256": sha(BASE / "concepto-original.md"),
    "type": "player_statement_relayed_by_ivan", "received_on": "2026-12-10",
    "edition": "unknown", "locator": "Petición inicial de este chat: ocho mensajes de Pedro, todos con etiqueta 14:50, 10/12/2026.",
    "extraction": "Transcripción pegada por Iván; sin acceso al dispositivo o a la conversación original.",
    "preservation": "Texto íntegro de los ocho mensajes en UTF-8; barras de fin de línea conservadas y salto final editorial. No se modifica la redacción.",
    "problems": ["Todas las etiquetas comparten hora; no se infiere un orden temporal más preciso.", "El teléfono se conserva solo en el original privado y no se reproduce en las vistas."],
})
data["status"] = "gm_review"
data["player"] = {"id": "player-pedro", "name": "Pedro", "assignment_status": "confirmed_by_ivan"}
data["context"] = {
    "date": "2026-12-10", "revision": 1, "audience": "game_master_review",
    "system_family": "Hitos", "universe_id": None, "campaign_id": None, "branch_id": None,
    "branch_note": "Misma preparación de la partida del hotel; campaña y rama sin confirmar. No modifica canon ni crónica.",
    "party_state": "Cuarto concepto recibido: Bohdan (Pedro), junto a Alan, Isidora y Valeria Tuercas.",
    "approval_state": "Concepto aportado por Pedro y asignación por Iván; infiltración en el Coro confirmada por Iván. Desarrollo y mecánica propuestos.",
}
data["concept"].update({
    "summary": "Bibliotecario de doble vida",
    "explicit_requests": [
        "Iván identifica este personaje como el de Pedro.",
        "Se llama Bohdan, tiene unos 35 años y procede de Europa del este.",
        "Trabaja como bibliotecario con textos antiguos, ayudando a compañeros de universidad.",
        "Esa ocupación es la tapadera de un agente, con la KGB como referencia de estilo, que lleva muchos años interpretando ese papel aquí.",
        "Su objetivo es repatriar objetos e información que puedan contribuir a su nación.",
        "Representa a un bibliotecario patoso y alegre; sus errores o problemas lo acercan a su objetivo real.",
        "Pedro pregunta si encajaría en neutral malo; no lo afirma como una decisión cerrada.",
        "Iván confirma: Se ha infiltrado en el Coro por su misión.",
    ],
    "interpretations": [
        "La torpeza es fingida: no presupone Reflejos bajos, incompetencia profesional ni accidentes que siempre lo favorezcan.",
        "La tapadera puede requerir competencia real de bibliotecario; se propone que sepa hacer el trabajo.",
        "Europa del este no determina país, idioma, nacionalidad ni servicio concreto. KGB se conserva como referencia, sin adscripción literal ni investigación histórica nueva.",
        "Lleva años con la tapadera; no se deduce que lleve esos mismos años dentro del Coro.",
        "Su finalidad nacional y el término repatriar describen su perspectiva; no prueban propiedad legítima de ningún objeto.",
        "La infiltración es un secreto personal conocido por Pedro e Iván; no se atribuye ese conocimiento al Coro ni a los demás personajes.",
        "Espiar y ocultar una lealtad no fija por sí solo sus límites morales. Neutral malo se conserva como duda descriptiva, sin importar una mecánica de alineamiento.",
    ],
    "new_proposals": [
        "Agente paciente de obtención de información, con buena observación y capacidad para sostener una identidad; formación de combate secundaria.",
        "Fortaleza 3, Reflejos 5, Voluntad 6 e Intelecto 6; nueve habilidades por 40 puntos; Drama 5.",
        "Análisis de inteligencia como segunda profesión, limitada a contrastar fuentes, evaluar información y preparar informes, no a todas las capacidades de un espía.",
        "Ocultismo 1 como rudimentos verdaderos aprendidos de un documento por acordar. No procede automáticamente de su trabajo ni de su infiltración. Sin habilidades arcanas.",
        "Cuatro hitos, rasgos, cita, complicación, equipo cotidiano y vínculos opcionales sujetos a revisión.",
        "Motivo para colaborar: observar y obtener información útil conservando acceso al grupo; no exige apropiarse del Sillón ni perjudicar a compañeros.",
    ],
    "clarification_questions": [
        "Concretar país y servicio, qué entiende por contribuir a su nación y quién decide la utilidad de un hallazgo.",
        "Acordar límites morales y cómo resolvería un conflicto entre una orden, su tapadera y sus compañeros; neutral malo sigue sin cerrar.",
        "Revisar el conocimiento sobrenatural: aceptar Ocultismo 1 con una fuente acordada o revisar la distribución si se desea desconocimiento total.",
        "Revisar la profesión Análisis de inteligencia, los cuatro hitos, la complicación y el equipo con Iván y Pedro.",
        "Acordar acceso y antigüedad en el Coro, contacto operativo y vías de entrega; no hay red de apoyo ni recursos asignados.",
    ],
})
data["narrative"].update({
    "name": "Bohdan", "age": 35, "age_note": "Aproximada, según Pedro.",
    "origin": "Europa del este; país pendiente", "profession": "Bibliotecario",
    "appearance": "Unos 35 años, procedente de Europa del este. Propuesta de interpretación: sonrisa fácil, gestos aparatosos y una disculpa preparada; aspecto físico y acento por decidir.",
    "public_background": "Bibliotecario que trabaja con textos antiguos y ayuda a compañeros de universidad. Lleva años asentado aquí; en público se muestra alegre y patoso. La universidad, su cargo exacto y los idiomas que domina siguen sin fijarse.",
    "motivations": [
        "Objetivo de Pedro: obtener objetos e información que contribuyan a su nación y repatriarlos.",
        "Confirmado por Iván: se ha infiltrado en el Coro por esa misión.",
        "Propuesta: mantener la confianza y el acceso que le da su identidad, incluso cuando sería más fácil mostrar su competencia real.",
    ],
    "personality": [
        "En la tapadera es alegre y patoso, tal como pide Pedro.",
        "Propuesta: en privado trabaja con paciencia, comprueba los datos y distingue lo observado de lo supuesto.",
        "La lealtad a su nación no determina si disfruta engañando, siente culpa o ha desarrollado afecto por sus compañeros.",
    ],
    "relationships": [
        "El Coro de la Última Escena: infiltración confirmada; el culto no conoce automáticamente su misión.",
        "Isidora, Alan y Valeria Tuercas son los otros personajes preparados. No se establece todavía una relación anterior con ninguno.",
        "Una persona de enlace sería coherente como propuesta; identidad, autoridad, contacto y medios pendientes.",
    ],
    "fears": ["Propuesta: que para cumplir una orden tenga que destruir una identidad y unas relaciones construidas durante años."],
    "roleplay_tips": [
        "Una equivocación puede darle un motivo para preguntar, volver a una sala o revisar una referencia; Pedro declara qué intenta conseguir.",
        "Ejemplos propuestos: traer un volumen equivocado para comparar las anotaciones, pedir ayuda para ordenar papeles mientras observa un sello, volver a buscar una libreta para comprobar quién sigue allí.",
        "El despiste no garantiza acceso ni éxito: otras personas pueden negarse, notar la maniobra o pedir explicaciones.",
        "Bajo presión, decide entre sostener el personaje patoso o actuar con precisión y arriesgar la tapadera.",
        "Propuesta de colaboración: protege a quienes le permiten seguir dentro y comparte información útil sin revelar necesariamente para quién trabaja.",
    ],
    "player_equipment": [
        "Propuesta para revisión: teléfono, libreta de referencias, lápices, carpeta y bolsa de trabajo.",
        "Credenciales universitarias, acceso a depósitos, medios de copia y permisos concretos por acordar.",
        "No se asignan armas, documentos falsos, material de espionaje ni financiación de su servicio.",
    ],
    "player_text": [
        "BORRADOR PRIVADO para Pedro e Iván. Contiene el secreto personal de Bohdan; no es una presentación para compartir con el grupo.",
        "La infiltración en el Coro está confirmada; el resto de propuestas requiere revisión.",
        "Ocultismo 1 propone conocimiento verdadero mínimo: su contenido y procedencia están pendientes. No se le atribuyen poderes ni encuentros sobrenaturales vividos.",
        "El encargo del hotel no establece que su servicio conozca el Sillón ni que le haya ordenado robarlo.",
    ],
    "pressure_notes": [
        "La torpeza fingida puede ser una táctica; sostenerla cuando alguien necesita ayuda puede convertirse en un coste real.",
        "Ni la misión ni la complicación obligan automáticamente a traicionar, abandonar o atacar al grupo.",
    ],
    "gm_only": [
        "No dar por hecho que Mara, el Coro o los demás PJ conocen su infiltración; tampoco fijar cómo reaccionarán al descubrirla.",
        "No establecer que el servicio sabe de los Mitos, de las facciones del hotel o del Sillón. Su objetivo general no equivale a una orden operativa concreta.",
        "Conservar país, servicio, superiores, rutas de entrega y antigüedad en el Coro abiertos hasta concretarlos.",
        "La pertenencia aparente no concede iniciación, rango, arsenal, dinero, transporte, documentos ni éxitos de infiltración fuera del hecho confirmado.",
        "Análisis de inteligencia no sustituye habilidades de engaño, percepción, combate, informática, cerrajería, idiomas ni magia.",
        "El conocimiento sobrenatural de Ocultismo 1 es una propuesta material pendiente: si se rechaza, revisar la mecánica; no aprobar una excepción a 0 de forma implícita.",
        "El vínculo grupal v1 describe solo a Alan, Isidora y Valeria. Se conserva como propuesta histórica; no se inserta retroactivamente a Bohdan en el trabajo del almacén.",
    ],
})
data["rules_engine"] = snapshot["rules_engine"]
used = {"manual-concept", "manual-characteristics", "manual-milestones", "manual-skills", "manual-skill-categories", "manual-quote_drama", "manual-derived", "manual-health", "manual-equipment"}
data["rules_references"] = [r for r in snapshot["references"] if r["id"] in used]
for rid, page, label in [
    ("manual-skill-functions", 25, "Funciones y límites de las categorías"),
    ("manual-librarian", 26, "Bibliotecario: archivos y búsqueda de información"),
    ("manual-professions", 28, "Nuevas profesiones y conocimiento verdadero de Ocultismo"),
]:
    ref = dict(data["rules_references"][0])
    ref.update(id=rid, page_pdf=page, label=label, rule="skills")
    data["rules_references"].append(ref)
basic_refs = ["manual-skills", "manual-skill-categories", "manual-skill-functions"]
rows = [
    ("Mantenerse en forma", "physical", 3, "Preparación física discreta propuesta; no es un especialista atlético."),
    ("Defensa personal", "combat", 3, "Formación básica de agente propuesta; da opciones para defenderse sin convertirlo en un combatiente de élite."),
    ("Ganarse la confianza", "interaction", 5, "La amabilidad abre conversaciones y mantiene relaciones; engañar sobre su identidad corresponde a Subterfugio."),
    ("Atento a los detalles", "perception", 6, "Observar documentos, conductas y cambios es central para obtener información; no implica infalibilidad."),
    ("Torpeza fingida", "subterfuge", 7, "Especialidad central: ocultar intenciones y sostener la tapadera. El nombre es un aspecto y no limita los usos de la categoría."),
    ("Lector de historia", "culture", 4, "Cultura general con aspecto histórico; no implica idiomas antiguos ni conocimientos verdaderos de los Mitos."),
    ("Bibliotecario", "profession", 6, "Capacidad real para buscar referencias, manejar archivos y trabajar con fondos antiguos; permisos y lenguas concretos pendientes."),
    ("Lecturas de ocultismo", "occultism", 1, "Propuesta de rudimentos auténticos; fuente y contenido por acordar, sin inferirlos del culto o los textos antiguos."),
    ("Análisis de inteligencia", "profession", 5, "Profesión propuesta para contrastar fuentes, evaluar la fiabilidad de información y redactar informes. No equivale a agente capaz de hacerlo todo."),
]
skills = []
for name, category, score, reason in rows:
    refs = basic_refs.copy()
    if category == "profession":
        refs += ["manual-librarian" if name == "Bibliotecario" else "manual-professions"]
    if category == "occultism":
        refs += ["manual-professions"]
    skills.append({"name": name, "category": category, "score": score, "narrative_reason": reason, "rule_refs": refs})
data["mechanics"].update({
    "characteristics": {"fortaleza": 3, "reflejos": 5, "voluntad": 6, "intelecto": 6},
    "characteristic_aspects": {"fortaleza": "Complexión corriente", "reflejos": "Gestos calculados", "voluntad": "Paciencia para años", "intelecto": "Relaciona indicios"},
    "milestones": [
        "Se asentó aquí bajo la identidad de un bibliotecario.",
        "Ayudó a universitarios a localizar textos antiguos.",
        "Aprendió a convertir sus despistes fingidos en oportunidades.",
        "Se infiltró en el Coro por una misión para su nación.",
    ],
    "skills": skills, "quote": "Perdón, creo que me he equivocado otra vez.",
    "drama": 5, "complication": "Atrapado en su propia tapadera.",
    "derived": {"aguante": 6, "resistencia": 18, "defensa": 13, "iniciativa": 8, "entereza": 9, "estabilidad_mental": 27, "bonificacion_dano_distancia": 0, "bonificacion_dano_cuerpo_a_cuerpo": 1, "degeneracion": 0},
    "section_refs": {"characteristics": ["manual-characteristics"], "milestones": ["manual-milestones"], "skills": basic_refs + ["manual-librarian", "manual-professions"], "quote_drama": ["manual-quote_drama"], "derived": ["manual-quote_drama", "manual-derived", "manual-health"], "equipment": ["manual-equipment"]},
})
data["cult"] = {
    "id": "faction-coro-ultima-escena", "name": "El Coro de la Última Escena", "player_name": "El Coro de la Última Escena",
    "relationship": "Infiltrado por su misión; confirmado por Iván. No se establece iniciación, rango ni antigüedad.",
    "campaign_decision": "Se ha infiltrado en el Coro por su misión. Véase decision-infiltracion-v1.md.",
}
data["adventure"] = {
    "id": "aventura-hotel-alvarez-honesto", "requirements": [],
    "fit_notes": [
        "Propuesta de función visible: acompañar la recogida por su capacidad para comprobar referencias, documentación y procedencia, sin autenticar automáticamente un artefacto.",
        "Motivo privado propuesto: observar qué interesa al Coro y valorar si la información sirve a su misión, manteniendo el acceso.",
        "No fijar una orden de apropiarse del Sillón ni conocimiento previo de sus propiedades. La lealtad secreta abre decisiones futuras, no impone un desenlace.",
    ],
}
data["party"] = {
    "reference_ids": ["pc-alan", "pc-isidora", "pc-natalia-engineer"],
    "overlap_notes": ["Bohdan e Isidora comparten profesión bibliotecaria; la deuda de Isidora y la misión de Bohdan dan motores distintos. No exige cambiar los conceptos.", "No se presupone que Bohdan conozca las deudas de Isidora ni los otros secretos personales."],
    "complementarity_notes": ["Propuesta: obtener información mediante confianza y engaño sostenido, mientras sus compañeros aportan sus capacidades ya definidas.", "La afinidad profesional con Isidora permite un encuentro anterior opcional; no establece misma universidad, relación jerárquica ni historia compartida."],
}
data["decisions"] = [
    {"id": "bohdan-concept-v1", "status": "received_player_statement", "source": "concepto-original.md", "decision": "Nombre, edad aproximada, origen amplio, tapadera, misión y actuación proporcionados por Pedro; asignación a Pedro por Iván."},
    {"id": "bohdan-infiltration-v1", "status": "confirmed_by_ivan", "date": "2026-12-10", "source": "decision-infiltracion-v1.md", "decision": "Infiltración en el Coro por su misión para la partida del hotel; sin extender aprobación a otras propuestas."},
    {"id": "bohdan-morality-v1", "status": "pending", "source": "concepto-original.md", "decision": "Neutral malo es una pregunta del jugador; límites morales pendientes, sin alineamiento mecánico añadido."},
    {"id": "bohdan-build-v1", "status": "proposed", "source": "Desarrollo desde el concepto y las referencias del manual leídas", "decision": "Distribución, rasgos, cuatro hitos, cita, complicación, equipo y Análisis de inteligencia pendientes de revisión."},
    {"id": "bohdan-occultism-v1", "status": "proposed_pending_answer", "source": "Manual físico p. 28 y ausencia de experiencia sobrenatural en el concepto", "decision": "Ocultismo 1 propone conocimiento verdadero mínimo, no confirmado; sin poderes. Revisar la distribución si no se acepta."},
]
paths = [BASE / "concepto-original.md", BASE / "decision-infiltracion-v1.md", BASE / "preparar-registro-v1.py"]
paths += sorted((BASE / "evidencia").glob("*.json"))
paths += [ROOT / path for path in [
    "sistemas/cultos-innombrables/tareas/hotel-alvarez-characters/personajes/pc-alan/personaje.json",
    "sistemas/cultos-innombrables/tareas/hotel-alvarez-characters/personajes/pc-isidora/personaje.json",
    "sistemas/cultos-innombrables/tareas/hotel-alvarez-characters/personajes/pc-natalia-engineer/personaje.json",
    "sistemas/cultos-innombrables/tareas/hotel-alvarez-characters/vinculo-grupo-v1.md",
    "sistemas/cultos-innombrables/fuentes/aventuras/hotel-alvarez-honesto/tareas/descomposicion-escenas/S00-encargo-mara/guion-direccion-v2.md",
    "sistemas/cultos-innombrables/tareas/generador-personajes/fuentes/hoja-oficial.pdf",
    "tools/characters.py",
]]
data["dependencies"] = [{"path": p.relative_to(ROOT).as_posix(), "sha256": sha(p)} for p in paths]
data["source_review"] = {
    "primary": "Extracción oficial manual-es, páginas físicas completas en evidencia/; integridad y ámbito verificados antes del cálculo.",
    "original_pdf_sha256": "0ca069db72c486921327b78adcee3b55fa9aae509f43ca8a27cc695cdc96edc9",
    "problems": ["El PDF del manual no está disponible para cotejo visual; se conserva su hash declarado.", "La extracción pierde glifos de categorías: se usan sus funciones textuales y categorías explícitas.", "Bibliotecario está identificado expresamente en p. 26; Análisis de inteligencia es una profesión nueva sometida al DJ según p. 28.", "No se ha hecho investigación histórica: KGB sigue siendo una referencia del jugador, no una adscripción factual."],
}
data["document_revisions"] = [{"revision": 1, "date": "2026-12-10", "status": "gm_review", "audience": "Pedro e Iván; borrador privado con secreto personal", "outputs": ["introduccion-pedro-v1.md", "dossier-dj-v1.md", "revision-v1.md", "validacion-v1.json", "ficha-bohdan-v1.pdf"], "note": "Vistas derivadas para revisión local. No exportación al grupo, canon, Metamundo ni crónica."}]
write_json(BASE / "personaje.json", data)
print("Registro propuesto de Bohdan creado; afiliación como infiltrado confirmada.")
