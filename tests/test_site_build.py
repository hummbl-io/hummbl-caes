"""
Tests for hummbl-caes static site compilation and JSON CDN schema integrity.
"""

import json
from pathlib import Path
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
PUBLIC_DIR = REPO_ROOT / "public"

class TestCaesSiteBuild(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import subprocess
        import sys
        res = subprocess.run([sys.executable, str(REPO_ROOT / "tools" / "build_site.py")], capture_output=True, text=True)
        assert res.returncode == 0, f"Build script failed: {res.stderr}"

    def test_public_artifacts_exist(self):
        self.assertTrue((PUBLIC_DIR / "index.html").is_file())
        self.assertTrue((PUBLIC_DIR / "_headers").is_file())
        self.assertTrue((PUBLIC_DIR / "manifest.json").is_file())
        self.assertTrue((PUBLIC_DIR / "api" / "data.json").is_file())
        self.assertTrue((PUBLIC_DIR / "api" / "pillars.json").is_file())
        self.assertTrue((PUBLIC_DIR / "api" / "safety.json").is_file())

    def test_html_structure(self):
        content = (PUBLIC_DIR / "index.html").read_text(encoding="utf-8")
        self.assertGreater(len(content), 10000)
        self.assertIn("<!DOCTYPE html>", content)
        self.assertIn("HUMMBL CAES", content)
        self.assertIn("caes.hummbl.dev", content)
        self.assertIn("Safety Posture Simulator", content)

    def test_api_schema(self):
        data = json.loads((PUBLIC_DIR / "api" / "data.json").read_text(encoding="utf-8"))
        self.assertEqual(data["subdomain"], "caes.hummbl.dev")
        self.assertEqual(len(data["pillars"]), 4)
        self.assertEqual(len(data["kill_switch_stages"]), 4)
        self.assertEqual(len(data["tempo_modes"]), 3)

if __name__ == "__main__":
    unittest.main()
