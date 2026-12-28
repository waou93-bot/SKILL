import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import comparer

ROOT = Path(__file__).resolve().parents[1]

class Comparaison(unittest.TestCase):
    def test_structure(self):
        core = comparer.read(ROOT/"SKILL.md")
        self.assertLess(len(core.encode()), 6000)
        for word in ("contre-exemple", "seuil mesurable", "Blocage confirmé", "arrêter immédiatement"):
            self.assertIn(word,core)
        self.assertTrue((ROOT/"references/surfaces.md").exists())

    def test_ordre_et_cache(self):
        fake = dict(seconds=1.5,inputs=100,cached=80,outputs=20,total=120,answer="OK",model=None)
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/"mesures"
            with patch("sys.argv",["comparer",str(out),str(ROOT),str(ROOT)]), patch.object(comparer,"run",return_value=fake):
                comparer.main()
            rows=[json.loads(comparer.read(p)) for p in sorted(out.glob("trial-*.json"))]
            self.assertEqual(len(rows),16)
            self.assertEqual([r["version"] for r in rows[:4]],[1,2,2,1])
            self.assertEqual([r["version"] for r in rows[8:12]],[2,1,1,2])
            self.assertIn("800 | 160 | 960 | 640",comparer.read(out/"mesures.md"))

    def test_stop(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch("sys.argv",["comparer",str(Path(tmp)/"mesures"),str(ROOT)]), patch.object(comparer,"run",side_effect=RuntimeError("refus")) as mocked:
                with self.assertRaises(RuntimeError):
                    comparer.main()
                self.assertEqual(mocked.call_count,1)

    def test_client(self):
        events=[{"type":"item.completed","item":{"type":"agent_message","text":"ok"}},
                {"type":"turn.completed","usage":{"input_tokens":120,"cached_input_tokens":80,"output_tokens":30,"reasoning_output_tokens":10}}]
        with patch("comparer.subprocess.run") as mocked:
            mocked.return_value.returncode=0
            mocked.return_value.stdout=b"\n".join(json.dumps(e).encode() for e in events)
            data=comparer.run("test")
            self.assertEqual(data["total"],150)
            self.assertIsNone(data["model"])
            self.assertIn("read-only",mocked.call_args.args[0])
            self.assertIn("--ephemeral",mocked.call_args.args[0])
