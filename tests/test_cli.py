import io
import unittest
from contextlib import redirect_stdout

from cache_lab.__main__ import main


class CliTests(unittest.TestCase):
    def test_prints_simulation_summary(self):
        output = io.StringIO()
        with redirect_stdout(output):
            exit_code = main(["--policy", "lru", "--capacity", "2", "A", "B", "A"])

        self.assertEqual(exit_code, 0)
        self.assertIn("policy=lru", output.getvalue())
        self.assertIn("hits=1", output.getvalue())
        self.assertIn("misses=2", output.getvalue())


if __name__ == "__main__":
    unittest.main()
