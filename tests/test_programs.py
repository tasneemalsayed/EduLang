"""Runs every program in tests/programs and compares it with its .expected file."""
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROGRAMS = ROOT / "tests" / "programs"


class TestPrograms(unittest.TestCase):

    def test_programs(self):
        for program in sorted(PROGRAMS.glob("*.edu")):
            with self.subTest(program=program.name):
                result = subprocess.run(
                    [sys.executable, str(ROOT / "main.py"), str(program)],
                    capture_output=True, text=True
                )
                actual = (result.stdout + result.stderr).strip()
                expected = program.with_suffix(".expected").read_text(encoding="utf-8").strip()

                # A line with no message only fixes the error type
                if expected == "Runtime error":
                    self.assertTrue(actual.startswith(expected), actual)
                else:
                    self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
