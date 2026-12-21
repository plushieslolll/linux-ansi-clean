import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('linux-ansi-clean.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_input_boundaries(self):
        self.check(['--text', '\x9b31mred\x9b0m'], '', 'red')
        self.check(['--text', 'x[31m'], '', 'x[31m')

    def test_examples(self):
        self.check([], '\x1b[31mred\x1b[0m\n', 'red')
        self.check([], 'x\x1b[2Ky', 'xy')

if __name__ == '__main__':
    unittest.main()
