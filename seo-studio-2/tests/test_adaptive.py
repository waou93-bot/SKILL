import tempfile
import unittest
from pathlib import Path
import sys
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import studio
import delivery

class Routing(unittest.TestCase):
    def test_duplicates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, end in [("a",b"\n"), ("b",b"\r\n")]:
                p = root/name
                (p/"references").mkdir(parents=True)
                (p/"SKILL.md").write_bytes(end.join([b"---",b"name: seo",b"description: test",b"---",b"body"]))
                (p/"references/strategy.md").write_text("same")
            def same():
                return studio.inventory([root])["duplicates"]["seo"]["identical"]
            self.assertTrue(same())
            (root/"a/references/strategy.md").write_text("changed")
            self.assertFalse(same())
            with patch.object(studio,"package_identity",side_effect=PermissionError()):
                self.assertFalse(same())

    def test_companion_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/"studio"
            with patch.object(studio,"ROOT",p):
                sibling = p.parent/"seo-site-preproduction"
                sibling.mkdir()
                self.assertEqual(delivery.companion_root(),sibling)
                nested = p/"seo-site-preproduction"
                nested.mkdir(parents=True)
                self.assertEqual(delivery.companion_root(),nested)

    def test_capacity_schema(self):
        schema=studio.load(studio.ROOT/"schemas/state.schema.json")
        data=studio.load(studio.ROOT/"templates/state.json")
        data["runtime"]["authorized_capacity"]=3
        self.assertFalse(studio.shape(data["runtime"],schema["properties"]["runtime"]))
        data["runtime"]["authorized_capacity"]=-1
        self.assertTrue(studio.shape(data["runtime"],schema["properties"]["runtime"]))
