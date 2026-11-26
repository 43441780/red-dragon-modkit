"""Smoke tests that do not need the game: package import + CLI wiring."""
import subprocess
import sys
import unittest


class TestPackage(unittest.TestCase):
    def test_import(self):
        import rdmodkit
        import rdmodkit.cli
        import rdmodkit.model_export
        self.assertTrue(rdmodkit.__version__)

    def test_cli_help(self):
        proc = subprocess.run([sys.executable, "-m", "rdmodkit", "--help"],
                              capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("export-model", proc.stdout)

    def test_cli_import_model_is_roadmap(self):
        proc = subprocess.run([sys.executable, "-m", "rdmodkit", "import-model", "x.obj"],
                              capture_output=True, text=True)
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("roadmap", (proc.stdout + proc.stderr).lower())


if __name__ == "__main__":
    unittest.main()
