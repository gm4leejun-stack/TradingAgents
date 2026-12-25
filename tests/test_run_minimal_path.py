import sys
import tempfile
import unittest
from pathlib import Path


class RunMinimalPathTests(unittest.TestCase):
    def test_repo_root_is_prepended_to_sys_path(self):
        from scripts.run_minimal import ensure_repo_root_on_path

        with tempfile.TemporaryDirectory() as tmp:
            original = list(sys.path)
            try:
                sys.path[:] = [tmp]
                ensure_repo_root_on_path(Path("/repo/scripts/run_minimal.py"))
                self.assertEqual(sys.path[0], "/repo")
            finally:
                sys.path[:] = original


if __name__ == "__main__":
    unittest.main()
