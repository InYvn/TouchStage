"""Exercise the release payload without starting AppKit or the host."""
from importlib import import_module
import io
import json
from pathlib import Path
import sys
import tempfile
import types
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from make_plugin_zip import ENTRY, PID, package


class PluginTest(unittest.TestCase):
    def setUp(self):
        self.name, self.blob = package()
        self.root = tempfile.TemporaryDirectory()
        self.addCleanup(self.root.cleanup)
        with zipfile.ZipFile(io.BytesIO(self.blob)) as z:
            self.assertIsNone(z.testzip())
            self.names = set(z.namelist())
            self.manifest = json.loads(z.read("plugin.json"))
            z.extractall(self.root.name)
        stub = types.ModuleType(ENTRY)
        stub.__path__ = [str(Path(self.root.name) / ENTRY)]
        sys.modules[ENTRY] = stub
        self.addCleanup(self.unload)

    def unload(self):
        for key in list(sys.modules):
            if key == ENTRY or key.startswith(ENTRY + "."):
                del sys.modules[key]

    def test_reproducible_archive(self):
        self.assertEqual((self.name, self.blob), package())
        self.assertEqual(self.name, f"{PID}-plugin-{self.manifest['version']}.zip")
        self.assertEqual(self.manifest["entry"], ENTRY)
        self.assertIn(ENTRY + "/__init__.py", self.names)
        self.assertTrue(all(k == "plugin.json" or k.startswith(ENTRY + "/") for k in self.names))
        self.assertFalse(any("__pycache__" in k for k in self.names))

    def test_version_mismatch(self):
        main = Path(self.root.name) / ENTRY / "__init__.py"
        main.write_text("VERSION = 'mismatch'\n")
        with self.assertRaisesRegex(ValueError, "VERSION"):
            package(Path(self.root.name))

    def test_presentation_order(self):
        mod = import_module(ENTRY + ".outline")
        self.assertEqual(mod.parse("4-2、1", 4), (3, 2, 1, 0))
        with self.assertRaises(ValueError):
            mod.parse("1,2,2", 4)
        self.assertIn(ENTRY + "/practice.pdf", self.names)


if __name__ == "__main__":
    unittest.main()
