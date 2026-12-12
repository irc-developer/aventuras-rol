import json
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from tools import characters


def make_character(scores=None):
    scores = scores or [5, 5, 5, 5, 5, 5, 5, 5]
    data = characters.blank_record("case-doctor", "Médica forense escéptica; quiere respuestas racionales.")
    data["status"] = "mechanical_draft"
    data["concept"].update({"summary": "médica forense escéptica", "explicit_requests": ["investigar"], "interpretations": ["prefiere la explicación racional"], "new_proposals": []})
    data["narrative"].update({"name": "Dra. Vega", "profession": "Médica forense", "public_background": "Busca respuestas en la evidencia."})
    data["mechanics"]["characteristics"] = {key: 5 for key in characters.ATTRIBUTES}
    data["mechanics"]["characteristic_aspects"] = {key: f"Rasgo {key}" for key in characters.ATTRIBUTES}
    categories = ["physical", "combat", "interaction", "perception", "subterfuge", "culture", "profession", "occultism"]
    data["mechanics"]["skills"] = [
        {"name": f"Habilidad {category}", "category": category, "score": score, "rule_refs": ["manual-skills", "manual-skill-categories"]}
        for category, score in zip(categories, scores)
    ]
    data["mechanics"].update({
        "milestones": ["Hito uno", "Hito dos", "Hito tres", "Hito cuatro"],
        "quote": "La evidencia habla.", "drama": 5, "complication": "Le cuesta confiar en los demás",
        "section_refs": {group: [f"manual-{group}"] for group in ["characteristics", "milestones", "quote_drama", "derived"]},
    })
    c = data["mechanics"]["characteristics"]
    combat = max(s["score"] for s in data["mechanics"]["skills"] if s["category"] == "combat")
    physical = max(s["score"] for s in data["mechanics"]["skills"] if s["category"] == "physical")
    occult = sum(s["score"] for s in data["mechanics"]["skills"] if s["category"] in {"occultism", "arcana"})
    aguante = c["fortaleza"] + c["voluntad"] // 2
    entereza = c["voluntad"] + c["intelecto"] // 2
    data["mechanics"]["derived"] = {
        "aguante": aguante, "resistencia": aguante * 3,
        "defensa": c["reflejos"] + max(physical, combat) + 5,
        "iniciativa": c["reflejos"] + c["intelecto"] // 2,
        "entereza": entereza, "estabilidad_mental": entereza * 3,
        "bonificacion_dano_distancia": combat // 4,
        "bonificacion_dano_cuerpo_a_cuerpo": (c["fortaleza"] + combat) // 4,
        "degeneracion": occult // 5,
    }
    data["rules_references"] = characters.reference_records()
    data["mechanics"]["section_refs"]["skills"] = ["manual-skills", "manual-skill-categories"]
    data["rules_engine"] = {"authority": "gameboard-rules-engine", "revision": characters.ENGINE_REVISION, "manifest_sha256": characters.MANIFEST_HASH, "source_sha256": characters.MANUAL_HASH, "source_status": "available_hash_matches"}
    return data


class CharacterTests(unittest.TestCase):
    def test_valid_noncombat_character_passes_bounded_checks(self):
        data = make_character([6, 1, 10, 9, 5, 4, 4, 1])
        self.assertEqual("valid_pending_game_master_review", characters.validate_character(data)["status"])

    def test_short_and_detailed_concepts_are_preserved(self):
        for concept in ("Médico", "Médica forense escéptica, dedicada a proteger a su hermana"):
            data = make_character()
            data["concept"]["original"] = concept
            self.assertEqual(concept, data["concept"]["original"])

    def test_arbitrary_and_conflicting_requests_remain_unresolved_until_clarified(self):
        data = make_character()
        data["status"] = "approved"
        data["concept"]["clarification_questions"] = ["¿Quiere resolver los problemas con violencia o evitarla?"]
        result = characters.validate_character(data)
        self.assertIn("aclaraciones materiales pendientes", " ".join(result["errors"]))

    def test_impossible_skill_budget_is_rejected(self):
        data = make_character()
        data["mechanics"]["skills"][0]["score"] = 10
        result = characters.validate_character(data)
        self.assertIn("habilidades debe sumar 40", " ".join(result["errors"]))

    def test_invalid_characteristic_range_and_total_are_rejected(self):
        data = make_character()
        data["mechanics"]["characteristics"]["fortaleza"] = 11
        result = characters.validate_character(data)
        self.assertIn("entre 1 y 10", " ".join(result["errors"]))

    def test_arcane_skill_contributes_to_degeneracion(self):
        data = make_character([5, 5, 5, 5, 5, 5, 3, 5])
        data["mechanics"]["skills"].append({"name": "Signo arcano", "category": "arcana", "score": 2, "rule_refs": ["manual-skills", "manual-skill-categories", "manual-skill-arcane"]})
        data["mechanics"]["derived"]["degeneracion"] = 1
        self.assertEqual("valid_pending_game_master_review", characters.validate_character(data)["status"])

    def test_wrong_derived_value_is_rejected(self):
        data = make_character()
        data["mechanics"]["derived"]["iniciativa"] += 1
        self.assertIn("iniciativa", " ".join(characters.validate_character(data)["errors"]))

    def test_missing_rule_reference_is_rejected(self):
        data = make_character()
        data["rules_references"] = [r for r in data["rules_references"] if r["rule"] != "skills"]
        self.assertIn("Falta referencia de reglas para skills", " ".join(characters.validate_character(data)["errors"]))

    def test_missing_prerequisite_check_is_explicitly_warned(self):
        data = make_character()
        data["mechanics"]["skills"].append({"name": "Hechizo", "category": "arcana", "score": 2, "rule_refs": ["manual-skills", "manual-skill-categories", "manual-skill-arcane"]})
        result = characters.validate_character(data)
        self.assertTrue(any("prerrequisitos" in warning for warning in result["warnings"]))

    def test_hidden_milestones_require_gm_approval(self):
        data = make_character()
        data["mechanics"]["hidden_milestones"] = ["Hito secreto"]
        self.assertIn("aprobación registrada", " ".join(characters.validate_character(data)["errors"]))

    def test_zero_basic_skill_requires_background_reason_and_gm_approval(self):
        data = make_character([0, 10, 5, 5, 5, 5, 5, 5])
        self.assertIn("aprobación del DJ", " ".join(characters.validate_character(data)["errors"]))
        data["mechanics"]["gm_approvals"] = [{"decision": "zero_skill", "approved": True, "reason": "El personaje tiene amnesia profesional."}]
        self.assertEqual("valid_pending_game_master_review", characters.validate_character(data)["status"])

    def test_party_reports_overlapping_concepts_without_rewriting_them(self):
        a = make_character(); b = make_character(); b["id"] = "case-doctor-two"
        result = characters.validate_party([a, b])
        self.assertIn("coincidentes", " ".join(result["findings"]))
        self.assertEqual("Médica forense escéptica; quiere respuestas racionales.", a["concept"]["original"])

    def test_party_flags_textually_similar_concepts_for_human_review(self):
        a = make_character(); b = make_character(); b["id"] = "case-doctor-two"
        b["concept"]["summary"] = "médica forense muy escéptica"
        result = characters.validate_party([a, b])
        self.assertIn("textualmente parecidos", " ".join(result["findings"]))

    def test_adventure_skill_gaps_are_reported_for_gm_review(self):
        data = make_character()
        result = characters.adventure_fit(data, [{"skill": "Cerrajería", "minimum": 2}])
        self.assertEqual(1, len(result["uncovered_requirements"]))

    def test_player_view_excludes_gm_only_information(self):
        data = make_character()
        data["narrative"]["gm_only"] = ["La hermana pertenece al culto antagonista."]
        markdown = characters.player_markdown(data)
        self.assertNotIn("culto antagonista", markdown)
        self.assertIn("Busca respuestas en la evidencia", markdown)

    def test_isolated_print_fixture_contains_no_gm_fields_in_player_view(self):
        fixture = json.loads((characters.ROOT / "tests/character_fixtures/player-view.json").read_text(encoding="utf-8"))
        rendered = characters.player_markdown(fixture)
        self.assertIn("Ejemplo sintético", rendered)
        self.assertNotIn("ESTE TEXTO ES PRIVADO", rendered)
        self.assertNotIn("Secreto reservado", rendered)

    def test_player_view_regenerates_after_approved_change(self):
        data = make_character()
        before = characters.player_markdown(data)
        data["narrative"]["roleplay_tips"] = ["Anota cada contradicción."]
        after = characters.player_markdown(data)
        self.assertNotEqual(before, after)
        self.assertIn("Anota cada contradicción", after)
        self.assertEqual("Médica forense escéptica; quiere respuestas racionales.", data["concept"]["original"])

    def test_character_sheet_pdf_handles_long_spanish_text_without_gm_spoilers(self):
        from pypdf import PdfReader

        data = make_character([4, 4, 4, 4, 4, 4, 3, 3])
        data["narrative"]["name"] = "Dra. Mercedes de la Cuesta y San Agustín-Ruiz"
        data["narrative"]["gm_only"] = ["PRUEBA PRIVADA: no debe aparecer en la hoja"]
        data["concept"]["summary"] = "Médica forense que investiga archivos olvidados y compara cada hallazgo con testimonios contradictorios antes de aceptar una explicación."
        data["mechanics"]["quote"] = "«Si el informe no explica la evidencia, volveremos al lugar hasta encontrar una respuesta»."
        data["mechanics"]["milestones"] = [
            "Obtuvo su plaza en el instituto después de una investigación universitaria que nadie quiso firmar.",
            "Aprendió a preservar pruebas durante una inundación que arrasó el archivo municipal.",
            "Dejó de hablar con su mentor cuando él alteró un informe para proteger a un testigo.",
            "Reconoció una marca idéntica en dos expedientes separados por treinta años.",
        ]
        data["mechanics"]["skills"] += [
            {"name": "Reconstrucción de escenas con múltiples testimonios", "category": "profession", "score": 3, "rule_refs": ["manual-skills", "manual-skill-categories"]},
            {"name": "Archivo y catalogación de documentos extensos", "category": "culture", "score": 3, "rule_refs": ["manual-skills", "manual-skill-categories"]},
            {"name": "Lectura de sellos y escrituras rituales", "category": "arcana", "score": 4, "rule_refs": ["manual-skills", "manual-skill-categories", "manual-skill-arcane"]},
        ]
        data["mechanics"]["derived"].update({"degeneracion": 1})
        data["rules_references"] = characters.reference_records()
        validation = characters.validate_character(data)
        self.assertEqual("valid_pending_game_master_review", validation["status"])
        self.assertEqual([], validation["errors"])

        output = characters.ROOT / "sistemas/cultos-innombrables/tareas/generador-personajes/.test-hoja-personaje.pdf"
        try:
            characters.derivative_character_sheet_pdf(data, output)
            reader = PdfReader(str(output))
            text = "\n".join(page.extract_text() or "" for page in reader.pages)
            self.assertEqual(3, len(reader.pages))  # game tracking plus overflow from 10 basic skills.
            self.assertIn("CULTOS INNOMBRABLES", text)
            self.assertIn("HABILIDADES ARCANAS", text)
            self.assertIn("ARMA O ATAQUE", text)
            self.assertIn("TRASTORNOS MENTALES", text)
            self.assertIn("Mercedes", text)
            self.assertIn("+2", text)
            self.assertNotIn("PRUEBA PRIVADA", text)
            self.assertNotIn("Secreto reservado", text)
            self.assertEqual((595.28, 841.89), tuple(round(v, 2) for v in reader.pages[0].mediabox[2:]))
        finally:
            output.unlink(missing_ok=True)

    def test_official_sheet_preserves_artwork_editable_fields_and_player_boundary(self):
        from pypdf import PdfReader
        import hashlib

        task = characters.ROOT / "sistemas/cultos-innombrables/tareas/generador-personajes"
        template = task / "fuentes/hoja-oficial.pdf"
        original_hash = hashlib.sha256(template.read_bytes()).hexdigest()
        data = characters.load_json(task / "ejemplos/personaje-sintetico.json")
        data["narrative"]["gm_only"] = ["PRIVATE_SENTINEL"]
        output = task / ".test-official-sheet.pdf"
        try:
            result = characters.character_sheet_pdf(data, output)
            self.assertEqual("official-acroform", result["layout"])
            self.assertTrue(result["editable"])
            filled, blank = PdfReader(output), PdfReader(template)
            blank_artwork = blank.pages[0].get_contents().operations
            filled_artwork = filled.pages[0].get_contents().operations
            self.assertEqual(blank_artwork, filled_artwork[1:1 + len(blank_artwork)])
            self.assertEqual(blank.pages[0].mediabox, filled.pages[0].mediabox)
            fields = filled.get_fields()
            self.assertEqual(226, len(fields))
            self.assertGreater(result["template_actions_removed"], 0)
            self.assertTrue(any(x.get_object().get("/AA") for x in blank.pages[0]["/Annots"]))
            self.assertTrue(all("/AA" not in x.get_object() for x in filled.pages[0]["/Annots"]))
            self.assertNotIn(b"/JavaScript", output.read_bytes())
            self.assertNotIn(b"AFNumber_Format", output.read_bytes())
            self.assertEqual(data["narrative"]["name"], fields["Nombre"]["/V"])
            self.assertEqual("14", fields["Defensa_1"]["/V"])
            self.assertEqual(data["mechanics"]["complication"], fields["Complicacion"]["/V"])
            self.assertEqual(data["mechanics"]["quote"], fields["Cita"]["/V"])
            for name in ("Nombre", "Concepto", "Culto", "Cita"):
                original_widget = next(x.get_object() for x in blank.pages[0]["/Annots"] if x.get_object().get("/T") == name)
                filled_widget = next(x.get_object() for x in filled.pages[0]["/Annots"] if x.get_object().get("/T") == name)
                self.assertEqual(original_widget["/Rect"], filled_widget["/Rect"])
            self.assertEqual("profession", result["extra_skill_icon_category"])
            self.assertEqual("/Yes", fields["Degeneracion_01"]["/V"])
            for name in ("Defensa_2", "Estado", "Herido_01", ".Pto_Drama_01"):
                # Names are normalized to their original widget /T names.
                field = fields.get(name.lstrip("."))
                self.assertIn(field.get("/V"), (None, "", "/Off"))
            self.assertEqual(2, len(filled.pages))
            self.assertIn(data["concept"]["summary"], filled.pages[1].extract_text().replace("\n", " "))
            self.assertNotIn("Complicacion", filled.pages[1].extract_text())
            self.assertNotIn("PRIVATE_SENTINEL", str(fields) + " ".join(p.extract_text() for p in filled.pages))
            self.assertEqual(original_hash, hashlib.sha256(template.read_bytes()).hexdigest())
        finally:
            output.unlink(missing_ok=True)

    def test_single_arcane_summary_uses_spare_editable_rows_without_extra_scores(self):
        from pypdf import PdfReader

        data = make_character([5, 5, 5, 5, 5, 5, 4, 5])
        summary = "Introduce una idea simple en alguien que veas.\nDebe ser creíble; el objetivo puede resistirse."
        data["mechanics"]["skills"].append({
            "name": "Susurros", "category": "arcana", "score": 1,
            "player_summary": summary, "gm_only": "PRIVATE_ARCANE_SENTINEL",
            "rule_refs": ["manual-skills", "manual-skill-categories", "manual-skill-arcane"],
        })
        output = characters.ROOT / "sistemas/cultos-innombrables/tareas/generador-personajes/.test-arcane-summary.pdf"
        try:
            result = characters.character_sheet_pdf(data, output)
            reader = PdfReader(output)
            fields = reader.get_fields()
            self.assertEqual(1, result["pages"])
            self.assertEqual(226, len(fields))
            self.assertEqual("Susurros", fields["Arcanas_01"]["/V"])
            self.assertEqual("1", fields["Arcanas_01_Num"]["/V"])
            for row, line in enumerate(summary.splitlines(), 2):
                self.assertEqual(line, fields[f"Arcanas_{row:02}"]["/V"])
                self.assertIn(fields[f"Arcanas_{row:02}_Num"].get("/V"), (None, ""))
            player_text = characters.player_markdown(data)
            self.assertIn(summary.replace("\n", " "), player_text)
            self.assertNotIn("PRIVATE_ARCANE_SENTINEL", player_text + str(fields))
        finally:
            output.unlink(missing_ok=True)

    def test_init_preserves_original_and_creates_only_task_draft(self):
        concept = characters.ROOT / "README.md"
        text_writes = []
        byte_writes = []
        with patch.object(Path, "exists", return_value=False), patch.object(Path, "mkdir"), patch.object(Path, "write_text", side_effect=lambda *args, **kwargs: text_writes.append((args, kwargs))), patch.object(Path, "write_bytes", side_effect=lambda *args, **kwargs: byte_writes.append((args, kwargs))):
            result = characters.initialize(SimpleNamespace(task="one-shot", id="protector", concept_file=str(concept)))
        self.assertIn("sistemas/cultos-innombrables/tareas/one-shot/personajes/protector", result["path"])
        self.assertEqual(concept.read_bytes(), byte_writes[0][0][0])
        self.assertEqual(1, len(text_writes))
        self.assertEqual("concept_received", json.loads(text_writes[0][0][0])["status"])


if __name__ == "__main__":
    unittest.main()
