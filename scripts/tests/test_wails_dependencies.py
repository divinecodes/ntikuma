import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[2]


class WailsDependencyTests(unittest.TestCase):
    def setUp(self):
        self.module_version = re.search(
            r"github.com/wailsapp/wails/v3\s+v(\S+)",
            (ROOT / "go.mod").read_text(),
        ).group(1)
        self.package = json.loads((ROOT / "frontend/package.json").read_text())
        self.lock = json.loads((ROOT / "frontend/package-lock.json").read_text())

    def test_go_module_and_frontend_runtime_match(self):
        self.assertEqual(
            self.package["dependencies"]["@wailsio/runtime"],
            self.module_version,
        )

    def test_lockfile_manifest_matches_runtime_pin(self):
        self.assertEqual(
            self.lock["packages"][""]["dependencies"]["@wailsio/runtime"],
            self.package["dependencies"]["@wailsio/runtime"],
        )

    def test_locked_runtime_matches_go_module(self):
        self.assertEqual(
            self.lock["packages"]["node_modules/@wailsio/runtime"]["version"],
            self.module_version,
        )


if __name__ == "__main__":
    unittest.main()
