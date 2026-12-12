"""Concept-led character records and bounded Cultos Innombrables validation.

This module validates arithmetic and record shape. It does not replace the
rules engine or certify choices that need a Game Master interpretation.
"""

from __future__ import annotations

import argparse
from difflib import SequenceMatcher
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SYSTEM = "cultos-innombrables"
EDITION = "unknown"
MODE = "rol"
MANUAL_HASH = "0d0c9aeed93122bd755110c1e7dd0d60461f0b641b79e6f44376b6f6cc0bd519"
ENGINE_REVISION = "19da680577965fb9f61a50b0169446d28b691d1f"
MANIFEST_HASH = "73871c9d785f86a6e6211723cccd6d1d60539ecac4fe17b376909d184a73dfbb"
ATTRIBUTES = ("fortaleza", "reflejos", "voluntad", "intelecto")
BASIC_SKILL_CATEGORIES = ("physical", "combat", "interaction", "perception", "subterfuge", "culture", "profession", "occultism")
STARTING_RULES = {
    "concept": {"page_pdf": 19},
    "characteristics": {"page_pdf": 20},
    "milestones": {"page_pdf": 21},
    "skills": {"page_pdf": 22},
    "quote_drama": {"page_pdf": 28},
    "derived": {"page_pdf": 29},
    "health": {"page_pdf": 54},
    "equipment": {"page_pdf": 63},
    "magic": {"page_pdf": 186},
    "cult_creation": {"page_pdf": 168},
}


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def safe_slug(value: str) -> str:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}", value):
        raise ValueError("El identificador debe usar minúsculas, números y guiones.")
    return value


def blank_record(character_id: str, original_concept: str, source_metadata: dict[str, Any] | None = None) -> dict[str, Any]:
    """Return a source-preserving draft; interpretation remains a later step."""
    return {
        "schema_version": 1,
        "id": character_id,
        "status": "concept_received",
        "system": {"id": SYSTEM, "edition": EDITION, "mode": MODE, "expansions": []},
        "concept": {
            "original": original_concept,
            "original_source": source_metadata,
            "explicit_requests": [],
            "interpretations": [],
            "new_proposals": [],
            "clarification_questions": [],
        },
        "narrative": {
            "name": None,
            "age": None,
            "profession": None,
            "appearance": None,
            "public_background": None,
            "motivations": [],
            "personality": [],
            "relationships": [],
            "fears": [],
            "roleplay_tips": [],
            "player_equipment": [],
            "player_text": [],
            "gm_only": [],
        },
        "mechanics": {
            "characteristics": {},
            "characteristic_aspects": {},
            "milestones": [],
            "hidden_milestones": [],
            "omitted_basic_categories": [],
            "skills": [],
            "quote": None,
            "drama": 5,
            "complication": None,
            "derived": {},
            "section_refs": {},
            "gm_approvals": [],
        },
        "rules_references": reference_records(),
        "rules_engine": {"authority": "gameboard-rules-engine", "revision": ENGINE_REVISION, "manifest_sha256": MANIFEST_HASH, "source_sha256": MANUAL_HASH, "source_status": "available_hash_matches"},
        "cult": {"id": None, "name": None, "player_name": None, "relationship": None, "campaign_decision": None},
        "adventure": {"id": None, "requirements": [], "fit_notes": []},
        "party": {"complementarity_notes": [], "overlap_notes": []},
        "decisions": [],
        "document_revisions": [],
    }


def current_rules_snapshot() -> dict[str, Any]:
    """Check the live read-only engine status and primary manual hash."""
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from tools.rpg import RulesBridge
    bridge = RulesBridge()
    status = bridge.fixed("status")
    fingerprint = bridge.fingerprint()
    source = next((s for s in status.get("sources", []) if s.get("id") == "manual-es"), None)
    if status.get("status") != "available" or not source or not source.get("available") or not source.get("hash_matches"):
        raise RuntimeError("El manual primario no está disponible o su hash no coincide; no se puede actualizar la evidencia de creación.")
    if status.get("game_id") != SYSTEM or status.get("edition") != EDITION or status.get("mode") != MODE or status.get("expansions") != []:
        raise RuntimeError("El motor devolvió un ámbito distinto al perfil Cultos fijado.")
    if source.get("sha256") != MANUAL_HASH:
        raise RuntimeError("Cambió el hash del manual; requiere una nueva revisión de reglas antes de emitir referencias.")
    return {"authority": "gameboard-rules-engine", "revision": fingerprint.get("revision"),
            "manifest_sha256": fingerprint.get("manifest_sha256"), "source_sha256": source.get("sha256"),
            "source_status": "available_hash_matches", "checked_at": fingerprint.get("captured_at")}


def initialize(args: argparse.Namespace) -> dict[str, Any]:
    task = safe_slug(args.task)
    char_id = safe_slug(args.id)
    source = Path(args.concept_file).expanduser().resolve(strict=True)
    if source.suffix.lower() not in {".txt", ".md"}:
        raise ValueError("El concepto original debe ser un archivo .txt o .md.")
    source_bytes = source.read_bytes()
    text = source.read_text(encoding="utf-8")
    if not text.strip():
        raise ValueError("El concepto original está vacío.")
    destination = (ROOT / "sistemas" / SYSTEM / "tareas" / task / "personajes" / char_id).resolve()
    if not destination.is_relative_to(ROOT / "sistemas" / SYSTEM / "tareas"):
        raise ValueError("La ruta del personaje debe permanecer en tareas de Cultos Innombrables.")
    if destination.exists():
        raise FileExistsError(destination)
    destination.mkdir(parents=True)
    original_path = destination / ("concepto-original" + source.suffix.lower())
    original_path.write_bytes(source_bytes)
    data = blank_record(char_id, text, {"filename": source.name, "sha256": hashlib.sha256(source_bytes).hexdigest()})
    (destination / "personaje.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"status": "concept_received", "path": destination.relative_to(ROOT).as_posix(), "original_preserved": True}


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def validate_character(data: dict[str, Any]) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    if data.get("schema_version") != 1:
        errors.append("schema_version debe ser 1.")
    if not isinstance(data.get("id"), str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}", data.get("id", "")):
        errors.append("id debe ser un identificador estable en minúsculas con guiones.")
    if data.get("system") != {"id": SYSTEM, "edition": EDITION, "mode": MODE, "expansions": []}:
        errors.append("El ámbito debe ser Hitos / cultos-innombrables / edición unknown / modo rol / sin expansiones.")

    concept = data.get("concept", {})
    if not isinstance(concept.get("original"), str) or not concept["original"].strip():
        errors.append("Falta conservar el concepto original del jugador.")
    if not isinstance(concept.get("explicit_requests"), list) or not isinstance(concept.get("interpretations"), list) or not isinstance(concept.get("new_proposals"), list):
        errors.append("Separa peticiones explícitas, interpretaciones y propuestas nuevas en listas.")
    questions = concept.get("clarification_questions", [])
    if data.get("status") in {"approved", "documents_ready", "ready_to_play"} and questions:
        errors.append("No se puede aprobar el personaje mientras queden aclaraciones materiales pendientes.")

    mechanics = data.get("mechanics", {})
    approvals = mechanics.get("gm_approvals", []) if isinstance(mechanics, dict) else []
    approved_decisions = {
        a.get("decision") for a in approvals
        if isinstance(a, dict) and a.get("approved") is True and isinstance(a.get("reason"), str) and a["reason"].strip()
    }
    characteristics = mechanics.get("characteristics", {})
    aspects = mechanics.get("characteristic_aspects", {})
    if set(characteristics) != set(ATTRIBUTES):
        errors.append("Las características deben ser Fortaleza, Reflejos, Voluntad e Intelecto.")
    elif any(not _is_int(characteristics[k]) or not 1 <= characteristics[k] <= 10 for k in ATTRIBUTES):
        errors.append("Cada característica debe ser un entero entre 1 y 10.")
    elif sum(characteristics.values()) != 20:
        errors.append("El presupuesto inicial de características debe sumar 20.")
    if set(aspects) != set(ATTRIBUTES) or any(not isinstance(aspects.get(k), str) or not aspects[k].strip() for k in ATTRIBUTES):
        errors.append("Cada característica necesita un rasgo descriptivo asociado.")

    milestones = mechanics.get("milestones", [])
    hidden = mechanics.get("hidden_milestones", [])
    if not isinstance(milestones, list) or len(milestones) != 4 or any(not isinstance(x, str) or not x.strip() for x in milestones):
        errors.append("El personaje necesita cuatro hitos biográficos.")
    if not isinstance(hidden, list) or len(hidden) > 2:
        errors.append("Como máximo puede proponer dos hitos ocultos.")
    if hidden and "hidden_milestones" not in approved_decisions:
        errors.append("Los hitos ocultos requieren aprobación registrada del DJ.")

    skills = mechanics.get("skills", [])
    if not isinstance(skills, list) or not 7 <= len(skills) <= 14:
        errors.append("Se esperan entre 7 y 14 habilidades; el manual recomienda 7–12.")
        skills = skills if isinstance(skills, list) else []
    names: set[str] = set()
    total = 0
    zero_skills = []
    for skill in skills:
        if not isinstance(skill, dict):
            errors.append("Cada habilidad debe ser un objeto con nombre, categoría y puntuación.")
            continue
        name, category, score = skill.get("name"), skill.get("category"), skill.get("score")
        if not isinstance(name, str) or not name.strip() or not isinstance(category, str) or not category.strip():
            errors.append("Cada habilidad necesita nombre y categoría.")
            continue
        if category not in {*BASIC_SKILL_CATEGORIES, "arcana"}:
            errors.append(f"Categoría de habilidad desconocida: {category}.")
        key = name.casefold()
        if key in names:
            errors.append(f"Habilidad duplicada: {name}.")
        names.add(key)
        if not _is_int(score) or not 0 <= score <= 10:
            errors.append(f"La puntuación de {name} debe ser un entero entre 0 y 10.")
            continue
        total += score
        if score == 0:
            zero_skills.append(skill)
            if category == "arcana":
                errors.append("Una habilidad arcana no puede usar la excepción de 0 reservada a una habilidad básica.")
    if total != 40:
        errors.append(f"El presupuesto inicial de habilidades debe sumar 40; suma {total}.")
    if len(zero_skills) > 1:
        errors.append("Como máximo una habilidad básica puede empezar en 0.")
    categories_present = {s.get("category") for s in skills if isinstance(s, dict)}
    omitted = mechanics.get("omitted_basic_categories", [])
    if not isinstance(omitted, list) or len(omitted) > 1 or any(x not in BASIC_SKILL_CATEGORIES for x in omitted):
        errors.append("Solo puede omitirse una categoría básica y debe ser una categoría oficial.")
        omitted = []
    unrepresented = set(BASIC_SKILL_CATEGORIES) - categories_present - set(omitted)
    if unrepresented:
        errors.append("Registra las categorías básicas ausentes como omitidas (máximo una): " + ", ".join(sorted(unrepresented)) + ".")
    if len(zero_skills) + len(omitted) > 1:
        errors.append("Como máximo una habilidad básica puede estar a 0 o quedar omitida.")
    if (zero_skills or omitted) and not (approved_decisions & {"zero_skill", "omitted_basic_category"}):
        errors.append("Una habilidad a 0 requiere justificación de trasfondo y aprobación del DJ.")

    if not isinstance(mechanics.get("quote"), str) or not mechanics["quote"].strip():
        errors.append("Falta la cita del personaje.")
    drama = mechanics.get("drama")
    if not _is_int(drama) or not 1 <= drama <= 10:
        errors.append("Drama debe ser un entero entre 1 y 10.")
    elif drama != 5:
        if "drama_adjustment" not in approved_decisions:
            errors.append("Un Drama inicial distinto de 5 necesita ajuste documentado y aprobación del DJ.")
        warnings.append("La validez del intercambio de puntos por Drama requiere revisión humana.")
    if not isinstance(mechanics.get("complication"), str) or not mechanics["complication"].strip():
        errors.append("Falta la complicación inicial.")

    refs = data.get("rules_references", [])
    if not isinstance(refs, list):
        refs = []
    engine = data.get("rules_engine", {})
    if not isinstance(engine, dict):
        engine = {}
    if (engine.get("authority") != "gameboard-rules-engine" or
            not isinstance(engine.get("revision"), str) or not re.fullmatch(r"[0-9a-f]{40}", engine.get("revision", "")) or
            not isinstance(engine.get("manifest_sha256"), str) or not re.fullmatch(r"[0-9a-f]{64}", engine.get("manifest_sha256", "")) or
            engine.get("source_sha256") != MANUAL_HASH or engine.get("source_status") != "available_hash_matches"):
        errors.append("Falta la huella del motor de reglas usada al recuperar la evidencia.")
    ref_ids = set()
    for ref in refs:
        if not isinstance(ref, dict) or not isinstance(ref.get("id"), str):
            errors.append("Cada referencia de reglas requiere id.")
            continue
        ref_ids.add(ref["id"])
        if (ref.get("authority") != "oficial" or ref.get("source_id") != "manual-es" or
                ref.get("sha256") != MANUAL_HASH or ref.get("game") != SYSTEM or
                ref.get("edition") != EDITION or ref.get("mode") != MODE or
                ref.get("expansions") != [] or
                ref.get("manifest_sha256") != engine.get("manifest_sha256") or
                ref.get("engine_revision") != engine.get("revision") or
                not _is_int(ref.get("page_pdf")) or ref.get("page_pdf") < 1):
            errors.append(f"Referencia mecánica incompleta o fuera de ámbito: {ref.get('id')}.")
    if not refs:
        errors.append("Falta la evidencia mecánica trazable del manual.")
    expected_ref_groups = {"characteristics", "milestones", "skills", "quote_drama", "derived"}
    present_groups = {r.get("rule") for r in refs if isinstance(r, dict)}
    for group in sorted(expected_ref_groups - present_groups):
        errors.append(f"Falta referencia de reglas para {group}.")
    section_refs = mechanics.get("section_refs", {})
    for group in expected_ref_groups:
        if not isinstance(section_refs, dict) or not any(ref_id in ref_ids for ref_id in section_refs.get(group, [])):
            errors.append(f"La sección mecánica {group} no enlaza una referencia válida.")
    if not isinstance(section_refs, dict) or not {"manual-skills", "manual-skill-categories"}.issubset(set(section_refs.get("skills", []))):
        errors.append("La sección de habilidades debe enlazar el reparto de puntos y sus categorías básicas.")
    for skill in skills:
        if isinstance(skill, dict):
            required_skill_refs = {"manual-skills", "manual-skill-categories"}
            if skill.get("category") == "arcana":
                required_skill_refs.add("manual-skill-arcane")
            if not required_skill_refs.issubset(set(skill.get("rule_refs", []))) or not required_skill_refs.issubset(ref_ids):
                errors.append(f"La habilidad {skill.get('name', '(sin nombre)')} no cita sus reglas de adquisición y categoría.")

    derived = mechanics.get("derived", {})
    if isinstance(characteristics, dict) and set(characteristics) == set(ATTRIBUTES) and all(_is_int(characteristics.get(k)) for k in ATTRIBUTES):
        skill_by_category = {s.get("category"): s.get("score") for s in skills if isinstance(s, dict) and _is_int(s.get("score"))}
        combat = max((s["score"] for s in skills if isinstance(s, dict) and s.get("category") == "combat" and _is_int(s.get("score"))), default=None)
        physical = max((s["score"] for s in skills if isinstance(s, dict) and s.get("category") == "physical" and _is_int(s.get("score"))), default=None)
        if combat is None or physical is None:
            warnings.append("No se pudo calcular Defensa/daño: hacen falta categorías combat y physical revisadas por el DJ.")
        else:
            endurance = characteristics["fortaleza"] + characteristics["voluntad"] // 2
            fortitude = characteristics["voluntad"] + characteristics["intelecto"] // 2
            expected = {
                "aguante": endurance,
                "resistencia": endurance * 3,
                "defensa": characteristics["reflejos"] + max(physical, combat) + 5,
                "iniciativa": characteristics["reflejos"] + characteristics["intelecto"] // 2,
                "entereza": fortitude,
                "estabilidad_mental": fortitude * 3,
                "bonificacion_dano_distancia": combat // 4,
                "bonificacion_dano_cuerpo_a_cuerpo": (characteristics["fortaleza"] + combat) // 4,
            }
            occult = sum(s["score"] for s in skills if isinstance(s, dict) and s.get("category") in {"occultism", "arcana"} and _is_int(s.get("score")))
            expected["degeneracion"] = occult // 5
            if not isinstance(derived, dict):
                errors.append("derived debe ser un objeto.")
            else:
                for key, value in expected.items():
                    if derived.get(key) != value:
                        errors.append(f"Valor derivado incorrecto en {key}: se esperaba {value}.")

    statuses = {"complete_for_review", "mechanically_validated", "approved", "ready_to_play"}
    if data.get("status") in statuses:
        warnings.append("La estructura de este validador no certifica por sí sola legalidad narrativa, interpretación de aspectos, requisitos arcanos ni adecuación a la aventura.")
    warnings.extend([
        "Revisar la cobertura de las ocho habilidades básicas: la extracción consultada pierde iconos de categoría.",
        "Revisar manualmente prerrequisitos, efectos y términos de cualquier habilidad arcana o equipo; el motor solo recupera evidencia.",
    ])
    return {
        "status": "invalid" if errors else "valid_pending_game_master_review",
        "system": SYSTEM,
        "character_id": data.get("id"),
        "errors": errors,
        "warnings": warnings,
        "rules_engine": {"capability": "read_only_evidence_retrieval", "mechanical_certification": False},
    }


def reference_records(engine: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    engine = engine or {"revision": ENGINE_REVISION, "manifest_sha256": MANIFEST_HASH}
    labels = {
        "concept": "Concepto y enfoque", "characteristics": "Características y rasgos",
        "milestones": "Hitos", "skills": "Habilidades", "quote_drama": "Cita y Drama",
        "skills_categories": "Categorías básicas de habilidades", "skills_arcane": "Habilidades arcanas",
        "derived": "Puntuaciones derivadas y complicación", "health": "Resistencia", "sheet": "Estructura de la hoja de personaje",
        "equipment": "Equipo", "magic": "Magia y habilidades arcanas", "cult_creation": "Creación colectiva del culto",
    }
    return [{
        "id": f"manual-{name}", "rule": name, "label": labels[name],
        "authority": "oficial", "source_id": "manual-es", "page_pdf": values["page_pdf"],
        "sha256": MANUAL_HASH, "source_title": "Cultos Innombrables — manual en castellano",
        "game": SYSTEM, "edition": EDITION, "mode": MODE, "expansions": [],
        "engine_revision": engine["revision"], "manifest_sha256": engine["manifest_sha256"],
    } for name, values in STARTING_RULES.items()] + [{
        "id": "manual-skill-categories", "rule": "skills", "label": labels["skills_categories"],
        "authority": "oficial", "source_id": "manual-es", "page_pdf": 23,
        "sha256": MANUAL_HASH, "source_title": "Cultos Innombrables — manual en castellano",
        "game": SYSTEM, "edition": EDITION, "mode": MODE, "expansions": [],
        "engine_revision": engine["revision"], "manifest_sha256": engine["manifest_sha256"],
    }, {
        "id": "manual-skill-arcane", "rule": "skills", "label": labels["skills_arcane"],
        "authority": "oficial", "source_id": "manual-es", "page_pdf": 28,
        "sha256": MANUAL_HASH, "source_title": "Cultos Innombrables — manual en castellano",
        "game": SYSTEM, "edition": EDITION, "mode": MODE, "expansions": [],
        "engine_revision": engine["revision"], "manifest_sha256": engine["manifest_sha256"],
    }, {
        "id": "manual-character-sheet", "rule": "sheet", "label": labels["sheet"],
        "authority": "oficial", "source_id": "manual-es", "page_pdf": 284,
        "sha256": MANUAL_HASH, "source_title": "Cultos Innombrables — manual en castellano",
        "game": SYSTEM, "edition": EDITION, "mode": MODE, "expansions": [],
        "engine_revision": engine["revision"], "manifest_sha256": engine["manifest_sha256"],
    }]


def player_markdown(data: dict[str, Any]) -> str:
    """Render only an explicit player allowlist; never copy GM-only values."""
    return "\n".join(_player_lines(data)).rstrip() + "\n"


def _player_lines(data: dict[str, Any]) -> list[str]:
    n = data.get("narrative", {})
    m = data.get("mechanics", {})
    safe = ["# " + str(n.get("name") or "Personaje"), "", str(n.get("profession") or ""), ""]
    if data.get("concept", {}).get("summary"):
        safe += ["## Concepto", str(data["concept"]["summary"]), ""]
    if data.get("cult", {}).get("player_name"):
        safe += ["**Culto:** " + str(data["cult"]["player_name"]), ""]
    if n.get("appearance"):
        safe += ["## Aspecto", str(n["appearance"]), ""]
    if n.get("public_background"):
        safe += ["## Historia", str(n["public_background"]), ""]
    for title, key in (("Motivaciones", "motivations"), ("Personalidad", "personality"), ("Relaciones", "relationships"), ("Ideas para interpretarlo", "roleplay_tips"), ("Equipo y recursos conocidos", "player_equipment"), ("Información para esta partida", "player_text")):
        values = n.get(key, [])
        if values:
            safe += [f"## {title}", *[f"- {value}" for value in values], ""]
    if m.get("characteristics"):
        safe += ["## Características", *[f"- {key.title()}: {value} — {m.get('characteristic_aspects', {}).get(key, '')}" for key, value in m["characteristics"].items()], ""]
    if m.get("milestones"):
        safe += ["## Hitos", *[f"- {value}" for value in m["milestones"]], ""]
    if m.get("skills"):
        safe += ["## Habilidades", *[f"- {s.get('name')}: {s.get('score')}" for s in m["skills"] if isinstance(s, dict)], ""]
        arcana_summaries = [s for s in m["skills"] if isinstance(s, dict)
                           and s.get("category") == "arcana" and s.get("player_summary")]
        if arcana_summaries:
            safe += ["## Cómo usar tus habilidades arcanas", *[
                f"- **{s.get('name')}:** " + str(s["player_summary"]).replace("\n", " ")
                for s in arcana_summaries], ""]
    if m.get("derived"):
        safe += ["## Valores de referencia", *[f"- {key.replace('_', ' ').title()}: {value}" for key, value in m["derived"].items()], ""]
    for label, key in (("Cita", "quote"), ("Complicación", "complication"), ("Drama", "drama")):
        if m.get(key) is not None:
            safe += [f"**{label}:** {m[key]}", ""]
    return safe


def _prepare_output(path: Path, replace: bool) -> Path:
    output = path.expanduser().resolve()
    if output.exists() and not replace:
        raise FileExistsError(f"El documento ya existe; usa --replace tras revisar la revisión anterior: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    return output


def player_pdf(data: dict[str, Any], path: Path, replace: bool = False) -> dict[str, Any]:
    try:
        from reportlab.lib.enums import TA_LEFT
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import mm
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
        from xml.sax.saxutils import escape
    except ImportError as exc:
        raise RuntimeError("PDF requiere reportlab en el intérprete seleccionado o el runtime de documentos de Codex.") from exc
    output = _prepare_output(path, replace)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="CharacterTitle", parent=styles["Title"], alignment=TA_LEFT, fontName="Helvetica-Bold", fontSize=18, leading=21, textColor="#111111", spaceAfter=5))
    styles.add(ParagraphStyle(name="CharacterHeading", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11, leading=13, textColor="#111111", spaceBefore=3, spaceAfter=2))
    styles.add(ParagraphStyle(name="CharacterBody", parent=styles["BodyText"], fontName="Helvetica", fontSize=9, leading=11.5, textColor="#111111", spaceAfter=2))
    story = []
    for line in _player_lines(data):
        if not line:
            story.append(Spacer(1, 1.5 * mm))
        elif line.startswith("# "):
            story.append(Paragraph(escape(line[2:]), styles["CharacterTitle"]))
        elif line.startswith("## "):
            story.append(Paragraph(escape(line[3:]), styles["CharacterHeading"]))
        elif line.startswith("- "):
            story.append(Paragraph("• " + escape(line[2:]), styles["CharacterBody"]))
        elif line.startswith("**") and ":**" in line:
            label, value = line[2:].split(":**", 1)
            story.append(KeepTogether([Paragraph(f"<b>{escape(label)}:</b>{escape(value)}", styles["CharacterBody"])]))
        else:
            story.append(Paragraph(escape(line), styles["CharacterBody"]))
    doc = SimpleDocTemplate(str(output), pagesize=A4, rightMargin=16 * mm, leftMargin=16 * mm, topMargin=13 * mm, bottomMargin=13 * mm, title="Personaje", author="Aventuras de rol")
    doc.build(story)
    return {"status": "draft_rendered", "path": str(output), "format": "pdf", "audience": "player_allowlist"}


def _sheet_text(canvas: Any, text: Any, x: float, y: float, max_width: float,
                *, size: float = 8.5, min_size: float = 6.5, font: str = "Helvetica",
                right: bool = False) -> None:
    """Draw one line without clipping; long content gets a smaller readable size."""
    from reportlab.pdfbase.pdfmetrics import stringWidth
    value = str(text or "")
    if not value:
        return
    font_size = size
    while font_size > min_size and stringWidth(value, font, font_size) > max_width:
        font_size -= 0.25
    canvas.setFillColorRGB(0.08, 0.09, 0.11)
    canvas.setFont(font, font_size)
    if right:
        canvas.drawRightString(x, y, value)
    else:
        canvas.drawString(x, y, value)


def _sheet_section(canvas: Any, title: str, x: float, y: float, width: float,
                   *, accent: Any, mm: float) -> None:
    canvas.setFillColorRGB(0.08, 0.09, 0.11)
    canvas.roundRect(x, y - 3.2 * mm, width, 7.2 * mm, 1.1 * mm, stroke=0, fill=1)
    canvas.setFillColorRGB(1, 1, 1)
    canvas.setFont("Helvetica-Bold", 8.2)
    canvas.drawString(x + 2.2 * mm, y - 1.1 * mm, title.upper())
    canvas.setStrokeColor(accent)
    canvas.setLineWidth(1.3)
    canvas.line(x, y - 4.2 * mm, x + width, y - 4.2 * mm)


def _strip_pdf_scripts(reader: Any) -> int:
    """Drop inherited form scripts in memory before cloning the original PDF."""
    from pypdf.generic import ArrayObject, DictionaryObject, IndirectObject

    seen: set[int] = set()
    pending = [reader.trailer["/Root"]]
    removed = 0
    while pending:
        obj = pending.pop()
        if isinstance(obj, IndirectObject):
            obj = obj.get_object()
        identity = id(obj)
        if identity in seen:
            continue
        seen.add(identity)
        if isinstance(obj, DictionaryObject):
            # /AA contains the publisher's numeric formatting/keystroke JS.
            # Remove before cloning so unused script objects are not copied.
            for key in ("/AA", "/OpenAction", "/JavaScript", "/JS", "/CO"):
                if key in obj:
                    obj.pop(key)
                    removed += 1
            action = obj.get("/A")
            if isinstance(action, IndirectObject):
                action = action.get_object()
            if isinstance(action, DictionaryObject) and action.get("/S") in {
                "/JavaScript", "/Launch", "/SubmitForm", "/ImportData", "/GoToR",
            }:
                obj.pop("/A")
                removed += 1
            pending.extend(obj.values())
        elif isinstance(obj, ArrayObject):
            pending.extend(obj)
    return removed


def character_sheet_pdf(data: dict[str, Any], path: Path, replace: bool = False) -> dict[str, Any]:
    """Fill the publisher's original PDF while retaining its artwork and widgets."""
    import io
    from copy import copy
    from pypdf import PdfReader, PdfWriter, Transformation
    from pypdf.generic import NameObject, RectangleObject
    from reportlab.pdfbase.pdfmetrics import stringWidth
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    from xml.sax.saxutils import escape

    validation = validate_character(data)
    if validation["errors"]:
        raise ValueError("La ficha requiere un registro sin errores: " + " ".join(validation["errors"]))
    template = ROOT / "sistemas/cultos-innombrables/tareas/generador-personajes/fuentes/hoja-oficial.pdf"
    if not template.is_file():
        raise FileNotFoundError("Falta la plantilla oficial: " + str(template))
    template_hash = hashlib.sha256(template.read_bytes()).hexdigest()
    if template_hash != "925a7019483956e24b2696ddad64c1a03f1c0259b467e5cd1367d63e69628e26":
        raise ValueError("La plantilla oficial cambió; revisar campos y geometría antes de generar.")
    output = _prepare_output(path, replace)
    if output.resolve() == template.resolve():
        raise ValueError("La plantilla oficial es inmutable.")
    reader = PdfReader(template)
    removed_actions = _strip_pdf_scripts(reader)
    writer = PdfWriter()
    writer.clone_document_from_reader(reader)
    # This original has 226 root widgets, also in /Annots, with stray /Parent
    # links to unnamed groups. Each widget already owns its /T and /FT.
    # Normalize those links only after checking identity and unique names.
    roots = writer.root_object["/AcroForm"]["/Fields"]
    widgets = writer.pages[0]["/Annots"]
    if set(x.idnum for x in roots) != set(x.idnum for x in widgets):
        raise ValueError("La plantilla cambió: revisar el árbol AcroForm antes de rellenar.")
    names = [str(x.get_object()["/T"]) for x in widgets]
    if len(set(names)) != len(names):
        raise ValueError("La plantilla contiene nombres de campo duplicados.")
    for ref in widgets:
        ref.get_object().pop("/Parent", None)
    by_name = {str(x.get_object()["/T"]): x.get_object() for x in widgets}
    # Header values belong above the publisher's writing lines. Preserve the
    # original widget rectangles instead of moving them below the labels.
    values: dict[str, Any] = {}
    annex: list[tuple[str, str]] = []

    def put(field: str, value: Any, title: str = "", *, numeric: bool = False) -> None:
        if value is None or value == "":
            return
        text = str(value)
        rect = by_name[field]["/Rect"]
        width = float(rect[2]) - float(rect[0]) - 5
        size = min(11 if numeric else 9, (float(rect[3]) - float(rect[1])) * 0.65)
        while size > 7 and stringWidth(text, "Helvetica", size) > width:
            size -= 0.25
        if stringWidth(text, "Helvetica", size) > width:
            annex.append((title or field, text))
            text = "Ver anexo"
            size = 8
        values[field] = (text, "/Helv", size)

    narrative = data.get("narrative", {})
    mechanics = data.get("mechanics", {})
    derived = mechanics.get("derived", {})
    cult = data.get("cult", {})
    for field, value in {
        "Nombre": narrative.get("name"), "Concepto": data.get("concept", {}).get("summary"),
        "Cita": mechanics.get("quote"), "Culto": cult.get("player_name") or cult.get("name"),
        "Complicacion": mechanics.get("complication"),
    }.items():
        put(field, value)
    for short, key in zip(("For", "Ref", "Vol", "Int"), ATTRIBUTES):
        put(short, mechanics.get("characteristic_aspects", {}).get(key))
        put(short + "_Num", mechanics.get("characteristics", {}).get(key), numeric=True)
    for field, value in {
        "Drama": mechanics.get("drama"), "Iniciativa": derived.get("iniciativa"),
        "Defensa_1": derived.get("defensa"), "Aguante": derived.get("aguante"),
        "Entereza": derived.get("entereza"),
        "Dano_1": f"+{derived['bonificacion_dano_cuerpo_a_cuerpo']}" if 'bonificacion_dano_cuerpo_a_cuerpo' in derived else None,
        "Dano_2": f"+{derived['bonificacion_dano_distancia']}" if 'bonificacion_dano_distancia' in derived else None,
    }.items():
        put(field, value, numeric=True)
    skills = mechanics.get("skills", [])
    used: set[int] = set()
    for row, category in enumerate(BASIC_SKILL_CATEGORIES, 1):
        found = next(((i, s) for i, s in enumerate(skills) if s.get("category") == category), None)
        if found:
            i, skill = found
            used.add(i)
            put(f"Habilidades_{row:02}", skill.get("name"), "Habilidad")
            put(f"Habilidades_{row:02}_Num", skill.get("score"), numeric=True)
    extra = [s for i, s in enumerate(skills) if i not in used and s.get("category") != "arcana"]
    if extra:
        category_names = dict(zip(BASIC_SKILL_CATEGORIES, (
            "Forma física", "Combate", "Interacción", "Percepción",
            "Subterfugio", "Cultura", "Profesión", "Ocultismo",
        )))
        put("Habilidades_09", extra[0].get("name"), "Habilidad adicional")
        put("Habilidades_09_Num", extra[0].get("score"), numeric=True)
        # The ninth row has no printed category icon. Reuse the matching native
        # vector artwork from a basic row, without importing its form widgets.
        source_row = BASIC_SKILL_CATEGORIES.index(extra[0]["category"]) + 1
        source_rect = by_name[f"Habilidades_{source_row:02}"]["/Rect"]
        target_rect = by_name["Habilidades_09"]["/Rect"]
        icon = copy(reader.pages[0])
        icon.pop("/Annots", None)
        icon.cropbox = RectangleObject((float(source_rect[0]) - 18,
                                       float(source_rect[1]),
                                       float(source_rect[0]) - 1,
                                       float(source_rect[3]) + 1))
        writer.pages[0].merge_transformed_page(
            icon, Transformation().translate(ty=float(target_rect[1]) - float(source_rect[1]))
        )
        annex.extend((f"Habilidad adicional ({category_names[s['category']]})",
                      f"{s['name']} ({s['score']})") for s in extra[1:])
    arcana = [s for s in skills if s.get("category") == "arcana"]
    for row, skill in enumerate(arcana[:3], 1):
        put(f"Arcanas_{row:02}", skill.get("name"), "Habilidad arcana")
        put(f"Arcanas_{row:02}_Num", skill.get("score"), numeric=True)
    # A single power can use the two otherwise empty rows for its player-facing
    # explanation. Retain the original widgets; explanation rows have no score.
    for skill in arcana:
        summary = str(skill.get("player_summary") or "").strip()
        if not summary:
            continue
        if len(arcana) == 1:
            from reportlab.lib.utils import simpleSplit

            rect = by_name["Arcanas_02"]["/Rect"]
            width = float(rect[2]) - float(rect[0]) - 5
            lines = simpleSplit(summary, "Helvetica", 8, width)
            if len(lines) <= 2:
                for row, text in enumerate(lines, 2):
                    values[f"Arcanas_{row:02}"] = (text, "/Helv", 8)
                continue
            put("Arcanas_02", "Resumen: ver anexo", "Resumen arcano")
        annex.append((f"Cómo usar {skill['name']}", summary))
    annex.extend(("Habilidad arcana", f"{s['name']} ({s['score']})") for s in arcana[3:])
    # One biography item may occupy multiple original writing lines.
    line = 1
    for milestone in mechanics.get("milestones", []):
        rows: list[str] = []
        row_text = ""
        for word in str(milestone).split():
            candidate = (row_text + " " + word).strip()
            if stringWidth(candidate, "Helvetica", 8) <= 219:
                row_text = candidate
            else:
                if row_text:
                    rows.append(row_text)
                row_text = word
        if row_text:
            rows.append(row_text)
        if line + len(rows) - 1 > 9:
            annex.append(("Hito", str(milestone)))
            continue
        for row_text in rows:
            put(f"Hitos_{line:02}", row_text, "Hito")
            line += 1
    # Degeneration is a permanent derived value; damage and resource counters
    # are deliberately left blank for play. Mark just the current value.
    degeneration = derived.get("degeneracion", 0)
    if isinstance(degeneration, int) and 1 <= degeneration <= 10:
        values[f"Degeneracion_{degeneration:02}"] = "/Yes"
    writer.update_page_form_field_values(None, values, auto_regenerate=False)
    if annex:
        buffer = io.BytesIO()
        styles = getSampleStyleSheet()
        story = [Paragraph("Continuación de la ficha", styles["Title"])]
        for title, text in annex:
            story.extend([Paragraph(escape(title), styles["Heading3"]), Paragraph(escape(text), styles["BodyText"]), Spacer(1, 8)])
        SimpleDocTemplate(buffer).build(story)
        for page in PdfReader(buffer).pages:
            writer.add_page(page)
    writer.add_metadata({"/Title": "Ficha de personaje - " + str(narrative.get("name") or "Sin nombre"),
                         "/Subject": "Ficha oficial cumplimentada; borrador pendiente de revisión del DJ"})
    with output.open("wb") as stream:
        writer.write(stream)
    # Check both canonical field values and widget appearance streams.
    result = PdfReader(output)
    actual = result.get_fields()
    for name, value in values.items():
        expected = value[0] if isinstance(value, tuple) else value
        if str(actual[name].get("/V")) != expected:
            raise ValueError("Valor AcroForm no conservado: " + name)
        widget = next(x.get_object() for x in result.pages[0]["/Annots"] if x.get_object().get("/T") == name)
        if str(widget.get("/V")) != expected or not widget.get("/AP", {}).get("/N"):
            raise ValueError("Apariencia o valor de widget ausente: " + name)
    return {"status": "draft_rendered", "path": str(output), "format": "pdf",
            "audience": "player_character_sheet", "layout": "official-acroform", "editable": True, "pages": len(result.pages),
            "template_sha256": template_hash,
            "template_actions_removed": removed_actions,
            "validation_status": validation["status"], "continuations": len(annex),
            "header_layout": "above-lines",
            "extra_skill_icon_category": extra[0]["category"] if extra else None}


def derivative_character_sheet_pdf(data: dict[str, Any], path: Path, replace: bool = False) -> dict[str, Any]:
    """Render a system-specific player sheet from the character JSON allowlist.

    This is a structure-based derivative. The publisher's editable blank PDF
    was identified but could not be retrieved in this environment, so no claim
    is made that this reproduces its original artwork or page geometry.
    """
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.units import mm
        from reportlab.pdfgen import canvas as pdf_canvas
        from reportlab.pdfbase.pdfmetrics import stringWidth
    except ImportError as exc:
        raise RuntimeError("La ficha PDF requiere reportlab en el intérprete seleccionado o runtime de Codex.") from exc

    validation = validate_character(data)
    if validation["errors"]:
        raise ValueError("La ficha requiere una ficha estructurada sin errores: " + " ".join(validation["errors"]))

    output = _prepare_output(path, replace)
    pdf = pdf_canvas.Canvas(str(output), pagesize=A4, pageCompression=1)
    pdf.setTitle("Hoja de personaje - Cultos Innombrables")
    pdf.setAuthor("Aventuras de rol")
    pdf.setSubject("Derivada del registro estructurado; pendiente de revisión del DJ")
    page_w, page_h = A4
    ink = (0.08, 0.09, 0.11)
    accent = (0.78, 0.43, 0.17)
    soft = (0.91, 0.90, 0.87)
    gray = (0.40, 0.41, 0.42)
    n = data.get("narrative", {})
    m = data.get("mechanics", {})
    cult = data.get("cult", {})
    derived = m.get("derived", {}) if isinstance(m.get("derived"), dict) else {}
    text_continuations: list[tuple[str, str]] = []
    margin = 10 * mm
    gap = 5 * mm
    left_w = 116 * mm
    right_x = margin + left_w + gap
    right_w = page_w - margin - right_x

    def frame() -> None:
        pdf.setFillColorRGB(1, 1, 1)
        pdf.rect(0, 0, page_w, page_h, stroke=0, fill=1)
        pdf.setStrokeColorRGB(*soft)
        pdf.setLineWidth(0.6)
        pdf.roundRect(6 * mm, 6 * mm, page_w - 12 * mm, page_h - 12 * mm, 3 * mm, stroke=1, fill=0)
        pdf.setFillColorRGB(*ink)
        pdf.rect(6 * mm, page_h - 13 * mm, page_w - 12 * mm, 7 * mm, stroke=0, fill=1)
        pdf.setFillColorRGB(*accent)
        pdf.rect(6 * mm, page_h - 13 * mm, 2.2 * mm, 7 * mm, stroke=0, fill=1)

    def label(text: str, x: float, y: float, size: float = 6.7) -> None:
        pdf.setFillColorRGB(*gray)
        pdf.setFont("Helvetica-Bold", size)
        pdf.drawString(x, y, text.upper())

    def line_field(label_text: str, value: Any, x: float, y: float, width: float,
                   *, size: float = 9, lines: int = 1, height: float = 7.5 * mm) -> None:
        label(label_text, x, y)
        value_y = y - 4.2 * mm
        pdf.setStrokeColorRGB(*soft)
        pdf.setLineWidth(0.55)
        for i in range(lines):
            yy = value_y - i * height
            pdf.line(x, yy - 1.3 * mm, x + width, yy - 1.3 * mm)
        if value is not None:
            words = str(value).split()
            rows: list[str] = []
            row = ""
            for word in words:
                candidate = f"{row} {word}".strip()
                if stringWidth(candidate, "Helvetica", size) <= width - 2 * mm:
                    row = candidate
                elif row:
                    rows.append(row)
                    row = word
                else:
                    _sheet_text(pdf, word, x + 1 * mm, value_y - 1.8 * mm, width - 2 * mm, size=size, min_size=6.5)
                    row = ""
            if row:
                rows.append(row)
            if len(rows) > lines:
                text_continuations.append((label_text or "Texto", str(value)))
            for i, row_text in enumerate(rows[:lines]):
                _sheet_text(pdf, row_text, x + 1 * mm, value_y - 1.8 * mm - i * height, width - 2 * mm, size=size, min_size=6.5)

    def metric(name: str, value: Any, x: float, y: float, width: float) -> None:
        label(name, x, y)
        box_x = x + width - 13 * mm
        pdf.setStrokeColorRGB(*gray)
        pdf.setLineWidth(0.7)
        pdf.roundRect(box_x, y - 5.2 * mm, 13 * mm, 8.5 * mm, 1 * mm, stroke=1, fill=0)
        if value is not None:
            pdf.setFillColorRGB(*ink)
            pdf.setFont("Helvetica-Bold", 10)
            pdf.drawCentredString(box_x + 6.5 * mm, y - 2.6 * mm, str(value))

    def track(name: str, maximum: int, x: float, y: float, width: float,
              *, empty: bool = True) -> None:
        _sheet_text(pdf, name.upper(), x, y + 1.1 * mm, 27 * mm, size=6.1, min_size=5.0, font="Helvetica-Bold")
        start = x + 28 * mm
        usable = width - 29 * mm
        cell = usable / maximum
        pdf.setStrokeColorRGB(*soft)
        pdf.setLineWidth(0.35)
        for i in range(maximum):
            if not empty and i == 0:
                pdf.setFillColorRGB(*soft)
                pdf.rect(start + i * cell, y - 1.8 * mm, cell, 4.2 * mm, stroke=0, fill=1)
            else:
                pdf.rect(start + i * cell, y - 1.8 * mm, cell, 4.2 * mm, stroke=1, fill=0)
            pdf.setFillColorRGB(*gray)
            pdf.setFont("Helvetica", 5.3)
            pdf.drawCentredString(start + (i + 0.5) * cell, y - 0.6 * mm, str(i + 1))

    def draw_primary() -> None:
        frame()
        pdf.setFillColorRGB(*ink)
        pdf.setFont("Helvetica-Bold", 15)
        pdf.drawString(margin, page_h - 22 * mm, "CULTOS INNOMBRABLES")
        pdf.setFillColorRGB(*accent)
        pdf.setFont("Helvetica-Bold", 8)
        pdf.drawRightString(page_w - margin, page_h - 21 * mm, "HOJA DE PERSONAJE")

        line_field("Nombre", n.get("name"), margin, page_h - 30 * mm, page_w - 2 * margin)
        y = page_h - 45 * mm
        line_field("Concepto", data.get("concept", {}).get("summary"), margin, y, page_w - 2 * margin, lines=2, height=5.8 * mm, size=8.2)
        line_field("Culto", cult.get("player_name") or cult.get("name"), margin, page_h - 57 * mm, page_w - 2 * margin, size=8)
        line_field("Cita", m.get("quote"), margin, page_h - 67 * mm, page_w - 2 * margin, size=8.2, lines=2, height=5.2 * mm)
        line_field("Complicación", m.get("complication"), margin, page_h - 79 * mm, page_w - 2 * margin, size=7.8, lines=2, height=5.2 * mm)

        y = page_h - 91 * mm
        _sheet_section(pdf, "Características", margin, y, page_w - 2 * margin, accent=pdf_color(accent), mm=mm)
        attrs = (("FOR", "fortaleza"), ("REF", "reflejos"), ("VOL", "voluntad"), ("INT", "intelecto"))
        col_w = (page_w - 2 * margin - 10 * mm) / 2
        for i, (short, key) in enumerate(attrs):
            col = i % 2
            row = i // 2
            x = margin + col * (col_w + 10 * mm)
            row_y = y - (12 + row * 10) * mm
            value = m.get("characteristics", {}).get(key)
            label(short, x, row_y + 1.3 * mm, size=7.2)
            pdf.setFont("Helvetica-Bold", 9)
            if value is not None:
                pdf.setFillColorRGB(*ink)
                pdf.drawString(x + 15 * mm, row_y + 1.3 * mm, str(value))
            desc = m.get("characteristic_aspects", {}).get(key, "")
            pdf.setStrokeColorRGB(*soft)
            pdf.line(x + 24 * mm, row_y, x + col_w, row_y)
            _sheet_text(pdf, desc, x + 25 * mm, row_y + 1.1 * mm, col_w - 26 * mm, size=7.3, min_size=6.5)

        left_top = y - 35 * mm
        _sheet_section(pdf, "Habilidades", margin, left_top, left_w, accent=pdf_color(accent), mm=mm)
        skills = [s for s in m.get("skills", []) if isinstance(s, dict) and s.get("category") != "arcana"]
        row_y = left_top - 10 * mm
        basic_rows = 9
        for i in range(basic_rows):
            skill = skills[i] if i < len(skills) else None
            pdf.setStrokeColorRGB(*soft)
            pdf.line(margin, row_y - 1.6 * mm, margin + left_w, row_y - 1.6 * mm)
            if skill:
                _sheet_text(pdf, skill.get("name", ""), margin + 1 * mm, row_y + 0.1 * mm, left_w - 21 * mm, size=7.9, min_size=6.5)
                pdf.setFillColorRGB(*ink)
                pdf.setFont("Helvetica-Bold", 8)
                pdf.drawRightString(margin + left_w - 2 * mm, row_y + 0.1 * mm, str(skill.get("score", "")))
            row_y -= 6 * mm
        arcana = [s for s in m.get("skills", []) if isinstance(s, dict) and s.get("category") == "arcana"]
        arc_y = row_y - 1 * mm
        _sheet_section(pdf, "Habilidades arcanas", margin, arc_y, left_w, accent=pdf_color(accent), mm=mm)
        row_y = arc_y - 10 * mm
        for i in range(3):
            skill = arcana[i] if i < len(arcana) else None
            pdf.setStrokeColorRGB(*soft)
            pdf.line(margin, row_y - 1.6 * mm, margin + left_w, row_y - 1.6 * mm)
            if skill:
                _sheet_text(pdf, skill.get("name", ""), margin + 1 * mm, row_y + 0.1 * mm, left_w - 21 * mm, size=7.9, min_size=6.5)
                pdf.setFillColorRGB(*ink)
                pdf.setFont("Helvetica-Bold", 8)
                pdf.drawRightString(margin + left_w - 2 * mm, row_y + 0.1 * mm, str(skill.get("score", "")))
            row_y -= 6 * mm

        right_top = left_top
        _sheet_section(pdf, "Drama", right_x, right_top, right_w, accent=pdf_color(accent), mm=mm)
        metric("Drama", m.get("drama"), right_x + 1 * mm, right_top - 8 * mm, right_w - 2 * mm)
        metric("Degeneración", derived.get("degeneracion"), right_x + 1 * mm, right_top - 18 * mm, right_w - 2 * mm)
        comb_y = right_top - 39 * mm
        _sheet_section(pdf, "Combate", right_x, comb_y, right_w, accent=pdf_color(accent), mm=mm)
        metric("Iniciativa", derived.get("iniciativa"), right_x + 1 * mm, comb_y - 8 * mm, right_w - 2 * mm)
        metric("Defensa", derived.get("defensa"), right_x + 1 * mm, comb_y - 16 * mm, right_w - 2 * mm)
        melee_damage = derived.get("bonificacion_dano_cuerpo_a_cuerpo")
        ranged_damage = derived.get("bonificacion_dano_distancia")
        metric("Daño C/C", f"+{melee_damage}" if melee_damage is not None else None, right_x + 1 * mm, comb_y - 24 * mm, right_w - 2 * mm)
        metric("Daño DIS.", f"+{ranged_damage}" if ranged_damage is not None else None, right_x + 1 * mm, comb_y - 32 * mm, right_w - 2 * mm)

        health_y = comb_y - 40 * mm
        _sheet_section(pdf, "Salud", right_x, health_y, right_w, accent=pdf_color(accent), mm=mm)
        metric("Aguante", derived.get("aguante"), right_x + 1 * mm, health_y - 7 * mm, right_w - 2 * mm)
        sanity_y = health_y - 19 * mm
        _sheet_section(pdf, "Cordura", right_x, sanity_y, right_w, accent=pdf_color(accent), mm=mm)
        metric("Entereza", derived.get("entereza"), right_x + 1 * mm, sanity_y - 7 * mm, right_w - 2 * mm)
        metric("Estabilidad mental", derived.get("estabilidad_mental"), right_x + 1 * mm, sanity_y - 17 * mm, right_w - 2 * mm)

        milestones_y = row_y - 2 * mm
        _sheet_section(pdf, "Hitos", margin, milestones_y, left_w, accent=pdf_color(accent), mm=mm)
        row_y = milestones_y - 9 * mm
        for i in range(9):
            item = m.get("milestones", [])[i] if i < len(m.get("milestones", [])) else None
            pdf.setStrokeColorRGB(*soft)
            pdf.line(margin, row_y - 1.6 * mm, margin + left_w, row_y - 1.6 * mm)
            if item:
                _sheet_text(pdf, item, margin + 1 * mm, row_y + 0.1 * mm, left_w - 2 * mm, size=7.3, min_size=6.3)
            row_y -= 5 * mm

        pdf.setFillColorRGB(*gray)
        pdf.setFont("Helvetica", 5.6)
        pdf.drawString(margin, 8.5 * mm, "Cultos Innombrables · hoja derivada del registro de personaje · referencias en la documentación del generador")
        pdf.drawRightString(page_w - margin, 8.5 * mm, "1")

    def pdf_color(rgb: tuple[float, float, float]) -> Any:
        from reportlab.lib.colors import Color
        return Color(*rgb)

    overflow_basic = [s for s in m.get("skills", []) if isinstance(s, dict) and s.get("category") != "arcana"][9:]
    overflow_arcana = [s for s in m.get("skills", []) if isinstance(s, dict) and s.get("category") == "arcana"][3:]
    draw_primary()
    pdf.showPage()
    frame()
    pdf.setFillColorRGB(*ink)
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(margin, page_h - 22 * mm, "CONTINUACIÓN DE JUEGO")
    _sheet_text(pdf, n.get("name") or "Personaje", margin, page_h - 31 * mm, page_w - 2 * margin, size=9, min_size=7)
    content_top = page_h - 43 * mm
    _sheet_section(pdf, "Arma o ataque / daño", margin, content_top, page_w - 2 * margin, accent=pdf_color(accent), mm=mm)
    for i in range(3):
        yy = content_top - (13 + i * 12) * mm
        pdf.setStrokeColorRGB(*soft)
        pdf.line(margin, yy - 1.5 * mm, page_w - margin - 28 * mm, yy - 1.5 * mm)
        pdf.line(page_w - margin - 25 * mm, yy - 1.5 * mm, page_w - margin, yy - 1.5 * mm)
        if i == 0:
            label("Arma o ataque", margin, yy + 1.2 * mm, size=5.8)
            label("Daño", page_w - margin - 24 * mm, yy + 1.2 * mm, size=5.8)

    resistance_y = content_top - 48 * mm
    _sheet_section(pdf, "Resistencia", margin, resistance_y, page_w - 2 * margin, accent=pdf_color(accent), mm=mm)
    for i, status in enumerate(("Herido", "Incapacitado", "Moribundo")):
        track(status, 15, margin, resistance_y - (9 + i * 6) * mm, page_w - 2 * margin)
    sanity_track_y = resistance_y - 34 * mm
    _sheet_section(pdf, "Estabilidad mental", margin, sanity_track_y, page_w - 2 * margin, accent=pdf_color(accent), mm=mm)
    for i, status in enumerate(("Alterado", "Trastornado", "Enloquecido")):
        track(status, 15, margin, sanity_track_y - (9 + i * 6) * mm, page_w - 2 * margin)

    mechanics_y = resistance_y - 72 * mm
    label("Degeneración actual · marca durante la partida", margin, mechanics_y + 6 * mm, size=6.4)
    for i in range(10):
        x = margin + 44 * mm + i * 12 * mm
        pdf.setStrokeColorRGB(*gray)
        pdf.roundRect(x, mechanics_y - 4 * mm, 8 * mm, 6 * mm, 0.8 * mm, stroke=1, fill=0)
        pdf.setFillColorRGB(*gray)
        pdf.setFont("Helvetica", 5.2)
        pdf.drawCentredString(x + 4 * mm, mechanics_y - 2 * mm, str(i + 1))
    label("Puntos dramáticos actuales · marca durante la partida", margin, mechanics_y - 11 * mm, size=6.4)
    for i in range(10):
        x = margin + 6 * mm + i * 12 * mm
        pdf.setStrokeColorRGB(*gray)
        pdf.circle(x, mechanics_y - 19 * mm, 2.4 * mm, stroke=1, fill=0)

    notes_y = mechanics_y - 29 * mm
    split_gap = 8 * mm
    half_w = (page_w - 2 * margin - split_gap) / 2
    _sheet_section(pdf, "Secuelas", margin, notes_y, half_w, accent=pdf_color(accent), mm=mm)
    _sheet_section(pdf, "Trastornos mentales", margin + half_w + split_gap, notes_y, half_w, accent=pdf_color(accent), mm=mm)
    for i in range(3):
        yy = notes_y - (10 + i * 8) * mm
        pdf.setStrokeColorRGB(*soft)
        pdf.line(margin, yy, margin + half_w, yy)
        pdf.line(margin + half_w + split_gap, yy, page_w - margin, yy)

    state_y = notes_y - 34 * mm
    _sheet_section(pdf, "Estado actual", margin, state_y, page_w - 2 * margin, accent=pdf_color(accent), mm=mm)
    for i in range(2):
        yy = state_y - (11 + i * 9) * mm
        pdf.setStrokeColorRGB(*soft)
        pdf.line(margin, yy, page_w - margin, yy)
    free_y = state_y - 30 * mm
    _sheet_section(pdf, "Notas de juego", margin, free_y, page_w - 2 * margin, accent=pdf_color(accent), mm=mm)
    for i in range(2):
        yy = free_y - (10 + i * 8) * mm
        pdf.setStrokeColorRGB(*soft)
        pdf.line(margin, yy, page_w - margin, yy)
    pdf.setFillColorRGB(*gray)
    pdf.setFont("Helvetica", 5.6)
    pdf.drawString(margin, 8.5 * mm, "Cultos Innombrables · hoja derivada del registro de personaje")
    pdf.drawRightString(page_w - margin, 8.5 * mm, "2")

    if text_continuations:
        pdf.showPage()
        pdf.setFillColorRGB(1, 1, 1)
        pdf.rect(0, 0, page_w, page_h, stroke=0, fill=1)
        _sheet_section(pdf, "Textos que requieren más espacio", margin, page_h - 16 * mm, page_w - 2 * margin, accent=pdf_color(accent), mm=mm)
        _sheet_text(pdf, n.get("name") or "Personaje", margin, page_h - 25 * mm, page_w - 2 * margin, size=10, min_size=7)
        y = page_h - 36 * mm
        for field_label, full_text in text_continuations:
            label(field_label or "Texto", margin, y, size=6.5)
            y -= 4 * mm
            words = full_text.split()
            row = ""
            for word in words:
                candidate = f"{row} {word}".strip()
                if stringWidth(candidate, "Helvetica", 8) <= page_w - 2 * margin:
                    row = candidate
                else:
                    _sheet_text(pdf, row, margin, y, page_w - 2 * margin, size=8, min_size=6.5)
                    pdf.setStrokeColorRGB(*soft)
                    pdf.line(margin, y - 1.5 * mm, page_w - margin, y - 1.5 * mm)
                    y -= 7 * mm
                    row = word
            if row:
                _sheet_text(pdf, row, margin, y, page_w - 2 * margin, size=8, min_size=6.5)
                y -= 7 * mm
            y -= 3 * mm
        pdf.setFillColorRGB(*gray)
        pdf.setFont("Helvetica", 5.6)
        pdf.drawString(margin, 8.5 * mm, "Cultos Innombrables · hoja derivada del registro de personaje")
        pdf.drawRightString(page_w - margin, 8.5 * mm, "3")

    if overflow_basic or overflow_arcana:
        pdf.showPage()
        pdf.setFillColorRGB(1, 1, 1)
        pdf.rect(0, 0, page_w, page_h, stroke=0, fill=1)
        _sheet_section(pdf, "Continuación de habilidades y notas", margin, page_h - 16 * mm, page_w - 2 * margin, accent=pdf_color(accent), mm=mm)
        pdf.setFillColorRGB(*gray)
        _sheet_text(pdf, n.get("name") or "Personaje", margin, page_h - 25 * mm, page_w - 2 * margin, size=10, min_size=7)
        entries = [("Habilidad", s) for s in overflow_basic] + [("Habilidad arcana", s) for s in overflow_arcana]
        y = page_h - 35 * mm
        for kind, skill in entries:
            pdf.setFillColorRGB(*gray)
            pdf.setFont("Helvetica-Bold", 6.5)
            pdf.drawString(margin, y + 2 * mm, kind.upper())
            _sheet_text(pdf, skill.get("name", ""), margin + 29 * mm, y + 2 * mm, page_w - 2 * margin - 47 * mm, size=8.5, min_size=6.5)
            pdf.setFillColorRGB(*ink)
            pdf.setFont("Helvetica-Bold", 9)
            pdf.drawRightString(page_w - margin, y + 2 * mm, str(skill.get("score", "")))
            pdf.setStrokeColorRGB(*soft)
            pdf.line(margin, y, page_w - margin, y)
            y -= 11 * mm
        pdf.setFillColorRGB(*gray)
        pdf.setFont("Helvetica", 5.6)
        pdf.drawString(margin, 8.5 * mm, "Cultos Innombrables · hoja derivada del registro de personaje")
        pdf.drawRightString(page_w - margin, 8.5 * mm, str(3 + int(bool(text_continuations))))
    pdf.save()
    return {"status": "draft_rendered", "path": str(output), "format": "pdf", "audience": "player_character_sheet",
            "layout": "structure-based-derivative", "validation_status": validation["status"],
            "pages": 2 + int(bool(text_continuations)) + int(bool(overflow_basic or overflow_arcana))}


def player_docx(data: dict[str, Any], path: Path, replace: bool = False) -> dict[str, Any]:
    try:
        from docx import Document
        from docx.shared import Cm, Pt
    except ImportError as exc:
        raise RuntimeError("DOCX requiere python-docx en el intérprete seleccionado o el runtime de documentos de Codex.") from exc
    output = _prepare_output(path, replace)
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Cm(21), Cm(29.7)
    section.top_margin = section.bottom_margin = Cm(1.6)
    section.left_margin = section.right_margin = Cm(1.8)
    normal = doc.styles["Normal"]
    normal.font.name = "Arial"
    normal.font.size = Pt(10)
    for line in _player_lines(data):
        if not line:
            continue
        if line.startswith("# "):
            doc.add_heading(line[2:], level=0)
        elif line.startswith("## "):
            doc.add_heading(line[3:], level=1)
        elif line.startswith("- "):
            doc.add_paragraph(line[2:], style="List Bullet")
        elif line.startswith("**") and ":**" in line:
            label, value = line[2:].split(":**", 1)
            p = doc.add_paragraph()
            p.add_run(label + ":").bold = True
            p.add_run(value)
        else:
            doc.add_paragraph(line)
    doc.core_properties.title = "Introducción y referencia de personaje"
    doc.core_properties.subject = "Borrador para jugador, derivado del registro estructurado"
    doc.save(output)
    return {"status": "draft_rendered", "path": str(output), "format": "docx", "audience": "player_allowlist"}


def gm_markdown(data: dict[str, Any]) -> str:
    """Render GM-only notes in a clearly private document."""
    n = data.get("narrative", {})
    m = data.get("mechanics", {})
    lines = ["# Dossier privado del DJ — " + str(n.get("name") or data.get("id", "personaje")), "",
             "> PRIVADO: contiene secretos, decisiones pendientes y referencias internas.", "",
             f"Estado: `{data.get('status', 'desconocido')}`", ""]
    for title, values in (("Secretos y material reservado", n.get("gm_only", [])),
                          ("Hitos ocultos", m.get("hidden_milestones", [])),
                          ("Decisiones de creación", data.get("decisions", [])),
                          ("Notas de integración", data.get("adventure", {}).get("fit_notes", []))):
        if values:
            lines += [f"## {title}"]
            for value in values:
                lines.append("- " + (json.dumps(value, ensure_ascii=False) if isinstance(value, dict) else str(value)))
            lines.append("")
    if data.get("concept", {}).get("summary"):
        lines += ["## Concepto del jugador", "", str(data["concept"]["summary"]), ""]
    for title, key in (("Motivaciones", "motivations"), ("Personalidad", "personality"), ("Relaciones", "relationships"), ("Miedos", "fears"), ("Límites y conducta bajo presión", "pressure_notes")):
        values = n.get(key, [])
        if values:
            lines += [f"## {title}"] + ["- " + str(value) for value in values] + [""]
    lines += ["## Mecánica", "", "```json", json.dumps(m, ensure_ascii=False, indent=2), "```", "", "## Evidencia", ""]
    for ref in data.get("rules_references", []):
        lines.append(f"- {ref.get('label', ref.get('rule'))}: `{ref.get('source_id')}`, página PDF física {ref.get('page_pdf')}, SHA-256 `{ref.get('sha256')}`.")
    return "\n".join(lines).rstrip() + "\n"


def validate_party(records: list[dict[str, Any]]) -> dict[str, Any]:
    findings: list[str] = []
    concepts: dict[str, list[tuple[str, str]]] = {}
    skill_users: dict[str, list[str]] = {}
    for record in records:
        cid = record.get("id", "sin-id")
        concept = record.get("concept", {}).get("summary", "")
        if concept:
            concepts.setdefault(concept.casefold().strip(), []).append((cid, concept.strip()))
        for skill in record.get("mechanics", {}).get("skills", []):
            if isinstance(skill, dict) and skill.get("category"):
                skill_users.setdefault(skill["category"], []).append(cid)
    concept_rows = [item for group in concepts.values() for item in group]
    for key, group in concepts.items():
        if len(group) > 1:
            findings.append("Conceptos coincidentes que conviene comparar con los jugadores: " + ", ".join(row[0] for row in group))
    for i, (left_id, left) in enumerate(concept_rows):
        for right_id, right in concept_rows[i + 1:]:
            if left.casefold().strip() != right.casefold().strip() and SequenceMatcher(None, left.casefold(), right.casefold()).ratio() >= 0.72:
                findings.append(f"Conceptos textualmente parecidos ({left_id}, {right_id}); revisar si dan fantasías distintas.")
    return {"status": "review_required", "characters": len(records), "shared_skill_categories": skill_users, "findings": findings,
            "notice": "La similitud textual solo sugiere revisión; no mide equivalencia narrativa, reparto de foco ni compatibilidad con una aventura."}


def adventure_fit(record: dict[str, Any], requirements: list[dict[str, Any]]) -> dict[str, Any]:
    skills = record.get("mechanics", {}).get("skills", [])
    missing = []
    for requirement in requirements:
        name = requirement.get("skill")
        minimum = requirement.get("minimum", 1)
        found = next((s for s in skills if isinstance(s, dict) and s.get("name", "").casefold() == str(name).casefold()), None)
        if not found or not _is_int(found.get("score")) or found["score"] < minimum:
            missing.append(requirement)
    return {"character_id": record.get("id"), "status": "review_required", "uncovered_requirements": missing,
            "notice": "Solo compara capacidades mecánicas declaradas; el DJ debe confirmar que la aventura admite otras soluciones y no exige una única ficha."}


def command(args: argparse.Namespace) -> dict[str, Any]:
    if args.command == "init":
        return initialize(args)
    if args.command == "references":
        snapshot = current_rules_snapshot()
        return {"status": "ok", "rules_engine": snapshot, "references": reference_records(snapshot)}
    if args.command == "validate":
        path = Path(args.file).resolve(strict=True)
        data = load_json(path)
        result = validate_character(data)
        if args.report:
            report_path = _prepare_output(Path(args.report), args.replace)
            report_path.write_text(json.dumps({
                "report_version": 1, "created_at": now(), "character_id": data.get("id"),
                "character_file": str(path), "character_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "validation": result,
            }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            result["report_path"] = str(report_path)
        return result
    if args.command == "player-md":
        data = load_json(Path(args.file))
        output = _prepare_output(Path(args.output), args.replace)
        output.write_text(player_markdown(data), encoding="utf-8")
        return {"status": "draft_rendered", "path": str(output), "audience": "player_allowlist"}
    if args.command == "gm-md":
        data = load_json(Path(args.file))
        output = _prepare_output(Path(args.output), args.replace)
        output.write_text(gm_markdown(data), encoding="utf-8")
        return {"status": "private_draft_rendered", "path": str(output), "audience": "game_master_only"}
    if args.command == "player-pdf":
        return player_pdf(load_json(Path(args.file)), Path(args.output), args.replace)
    if args.command == "sheet-pdf":
        return character_sheet_pdf(load_json(Path(args.file)), Path(args.output), args.replace)
    if args.command == "player-docx":
        return player_docx(load_json(Path(args.file)), Path(args.output), args.replace)
    if args.command == "party":
        records = [load_json(Path(p)) for p in args.files]
        result = validate_party(records)
        if args.adventure_requirements:
            requirements = load_json(Path(args.adventure_requirements))
            if not isinstance(requirements, list):
                raise ValueError("El archivo de requisitos debe contener una lista JSON.")
            result["adventure_fit"] = [adventure_fit(record, requirements) for record in records]
        return result
    raise ValueError("Comando desconocido.")


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="characters", description="Flujo trazable de creación de personajes desde concepto.")
    sub = p.add_subparsers(dest="command", required=True)
    x = sub.add_parser("init", help="Conserva el concepto original y crea un borrador vacío.")
    x.add_argument("--id", required=True); x.add_argument("--task", required=True); x.add_argument("--concept-file", required=True)
    x = sub.add_parser("references", help="Enumera las referencias del perfil Cultos.")
    x = sub.add_parser("validate", help="Valida estructura y cálculos acotados del JSON."); x.add_argument("file"); x.add_argument("--report"); x.add_argument("--replace", action="store_true")
    x = sub.add_parser("player-md", help="Genera una vista Markdown mediante lista permitida."); x.add_argument("file"); x.add_argument("--output", required=True); x.add_argument("--replace", action="store_true")
    x = sub.add_parser("gm-md", help="Genera el dossier privado del DJ."); x.add_argument("file"); x.add_argument("--output", required=True); x.add_argument("--replace", action="store_true")
    x = sub.add_parser("player-pdf", help="Genera un PDF A4 con la vista permitida para el jugador."); x.add_argument("file"); x.add_argument("--output", required=True); x.add_argument("--replace", action="store_true")
    x = sub.add_parser("sheet-pdf", help="Genera una ficha Cultos desde el registro estructurado."); x.add_argument("file"); x.add_argument("--output", required=True); x.add_argument("--replace", action="store_true")
    x = sub.add_parser("player-docx", help="Genera un DOCX editable con la vista permitida para el jugador."); x.add_argument("file"); x.add_argument("--output", required=True); x.add_argument("--replace", action="store_true")
    x = sub.add_parser("party", help="Resume categorías compartidas para revisión de grupo."); x.add_argument("files", nargs="+"); x.add_argument("--adventure-requirements")
    return p


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = parser().parse_args(argv)
    try:
        result = command(args)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result.get("status") not in {"invalid"} else 1
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "operational_error", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
