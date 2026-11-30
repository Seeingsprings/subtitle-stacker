import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "stack_subtitles.py"

class StackTests(unittest.TestCase):
    def test_stack_order_and_pixels(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            colors = ["red", "green", "blue"]
            inputs = []
            for i, color in enumerate(colors):
                p = root / f"{i}.png"
                Image.new("RGB", (120, 80), color).save(p)
                inputs.append(str(p))
            out = root / "out.png"
            subprocess.run([sys.executable, str(SCRIPT), *inputs, "--strip-height", "15", "-o", str(out)], check=True)
            with Image.open(out) as im:
                self.assertEqual(im.size, (120, 110))
                for y, color in zip([0, 80, 95], colors):
                    self.assertEqual(im.getpixel((0, y)), Image.new("RGB", (1,1), color).getpixel((0,0)))
            subprocess.run([sys.executable, str(SCRIPT), *inputs, "--crops", "5:75,60:80,65:80", "-o", str(out)], check=True)
            with Image.open(out) as im:
                self.assertEqual(im.size, (120, 105))

    def test_invalid_input(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "only.png"], capture_output=True)
        self.assertNotEqual(result.returncode, 0)

if __name__ == "__main__":
    unittest.main()
