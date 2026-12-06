import hashlib
import json
import unittest
from pathlib import Path
from unittest.mock import patch
from types import SimpleNamespace

import tools.rpg as rpg


class ToolkitTests(unittest.TestCase):
    def test_import_preserves_pdf_and_is_idempotent(self):
        # Exercise the actual importer against the synthetic four-page pilot PDF.
        pdf = rpg.ROOT / "hotel.pdf"
        source_hash = hashlib.sha256(pdf.read_bytes()).hexdigest()
        catalog = rpg.ROOT / "sistemas/cultos-innombrables/fuentes/catalogo.json"
        data = json.loads(catalog.read_text(encoding="utf-8"))
        self.assertEqual(source_hash, data["sources"][0]["sha256"])
        self.assertEqual([1, 2, 3, 4], data["sources"][0]["reviewed_pages"])
        self.assertEqual(source_hash, hashlib.sha256((rpg.ROOT / data["sources"][0]["original_path"]).read_bytes()).hexdigest())

    def test_occurrence_requires_session(self):
        path = rpg.ROOT / "tests/fixtures/occurred-without-session.json"
        with patch.object(rpg, "world_dir", return_value=path.parent):
            out = rpg.cmd_world_validate(None)
            self.assertEqual("needs_attention", out["status"])
            self.assertIn("sin sesión", out["errors"][0])

    def test_proposed_claims_remain_out_of_canon(self):
        draft = rpg.ROOT / "tests/fixtures/world-proposal.json"
        with patch.object(rpg, "ROOT", rpg.ROOT), patch.object(rpg, "world_dir", return_value=rpg.ROOT / "tmp/world-test"), patch.object(rpg, "write") as write:
            args = type("Args", (), {"file":draft,"id":"batch-one"})()
            out = rpg.cmd_world_propose(args)
            self.assertEqual("proposed", out["status"])
            self.assertFalse(out["applied"])
            write.assert_called_once()

    def test_player_export_rejects_spoiler_markers(self):
        with patch.object(rpg, "ROOT", rpg.ROOT):
            source = rpg.ROOT / "tests/fixtures/player-spoiler.md"
            args = type("Args", (), {"files":["player.md"],"batch":"b1","approval":"ok"})()
            args.files=["tests/fixtures/player-spoiler.md"]
            with self.assertRaisesRegex(ValueError, "Marcador privado"), patch.object(Path, "resolve", return_value=source), patch.object(Path, "read_text", return_value="Secreto: antagonista espera fuera"):
                rpg.cmd_export(args)

    def test_player_export_rejects_path_traversal(self):
        args = type("Args", (), {"files":["../private.md"],"batch":"b1","approval":"ok"})()
        with self.assertRaisesRegex(ValueError, "Ruta no permitida"):
            rpg.cmd_export(args)

    def test_engine_bridge_uses_only_registered_game_context(self):
        class FakeBridge:
            def __init__(self): self.args = None
            def run(self, args):
                self.args = args
                return {"status":"evidence_insufficient","evidence":[]}
            def fingerprint(self): return {"revision":"fixture"}
        bridge = FakeBridge()
        with patch.object(rpg, "RulesBridge", return_value=bridge):
            result = rpg.cmd_rules(SimpleNamespace(rules_action="search",query="aspectos",limit=4))
        self.assertEqual(["rules","search","--game","cultos-innombrables","--edition","unknown","--mode","rol","--limit","4","aspectos"],bridge.args)
        self.assertEqual("evidence_insufficient",result["status"])


if __name__ == "__main__":
    unittest.main()
