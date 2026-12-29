"""Invariants des parcours locaux. Les tests de texte ne prouvent pas le comportement du modèle."""
from pathlib import Path
import re
import unittest

ROOT=Path(__file__).resolve().parents[2]

def document(name, path="SKILL.md"):
    return (ROOT/name/path).read_text(encoding="utf-8-sig")

class Parcours(unittest.TestCase):
    def require(self,*paths):
        if any(not (ROOT/name/"SKILL.md").exists() for name in paths):
            self.skipTest("Modules non installés ensemble")

    def test_publication(self):
        names=("seo-studio-3","seo-content-engine")
        self.require(*names)
        contracts=[document(name).split("## Publication et responsabilités")[1].split("<!-- FIN_CONTRAT_PUBLICATION -->")[0].strip() for name in names]
        self.assertEqual(contracts[0],contracts[1])
        for word in ("draft","review","automatic","séparables","brouillon"):
            self.assertIn(word,contracts[0])

    def test_architecture(self):
        self.require("seo-content-engine")
        guide=document("seo-content-engine","references/strategy.md")
        self.assertEqual(guide.count("## Architecture et intentions"),1)
        for action in ("update","merge","create","investigate"):
            self.assertIn(action,guide)

    def test_ai(self):
        self.require("geo","ai-seo")
        self.assertIn("ai-seo",document("geo"))
        self.assertIn("préférer geo",document("ai-seo"))

    def test_guide(self):
        route=document("seo","references/orientation.md")
        for skill in ("seo-audit","seo-post-deploy","seo-opportunity-loop","seo-semantic-pass","pseo","geo","ai-seo","seo-footer","seo-site-preproduction","seo-studio-master","seo-studio-2","seo-studio-3","seo-content-engine"):
            self.assertIn(skill,route)

    def test_liens(self):
        for name in ("pSEO","seo-audit","seo-post-deploy","seo-studio-3"):
            if not (ROOT/name/"SKILL.md").exists():
                continue
            for link in re.findall(r"\]\((references/[^)#]+)",document(name)):
                self.assertTrue((ROOT/name/link).is_file(),link)
