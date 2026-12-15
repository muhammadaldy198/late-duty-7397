import os
import subprocess
import sys
import tempfile
import unittest

import main

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "main.py")
EXPECTED = main.LINE.encode("utf-8")


def run(out_dir):
    env = {k: v for k, v in os.environ.items() if k != "ENTRY_OUTPUT"}
    env["MAKEFUN_OUTPUT_DIR"] = out_dir
    subprocess.run([sys.executable, "-P", "-s", SCRIPT], env=env, check=True, cwd="/")
    with open(os.path.join(out_dir, "entry.txt"), "rb") as f:
        return f.read()


class EntryTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_exact_bytes(self):
        self.assertEqual(run(self.tmp.name), EXPECTED)
        self.assertEqual(
            EXPECTED,
            "I'm late: I held the door for a funeral at 8:40 and now I'm carrying Derek.".encode("utf-8"),
        )

    def test_no_trailing_newline(self):
        data = run(self.tmp.name)
        self.assertFalse(data.endswith(b"\n") or data.endswith(b"\r"))

    def test_length(self):
        n = len(run(self.tmp.name).decode("utf-8"))
        self.assertTrue(1 <= n <= 200, n)

    def test_deterministic(self):
        a = run(os.path.join(self.tmp.name, "a"))
        b = run(os.path.join(self.tmp.name, "b"))
        self.assertEqual(a, b)

    def test_output_dir_created(self):
        out = os.path.join(self.tmp.name, "new", "nested")
        self.assertFalse(os.path.exists(out))
        self.assertEqual(run(out), EXPECTED)
        self.assertTrue(os.path.isfile(os.path.join(out, "entry.txt")))

    def test_validate_accepts_line(self):
        main.validate(main.LINE)

    def test_validate_rejects(self):
        for bad in ["", "   ", "late\nline", "late\rline", "late" + "x" * 197, "on time today"]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    main.validate(bad)


if __name__ == "__main__":
    unittest.main()
