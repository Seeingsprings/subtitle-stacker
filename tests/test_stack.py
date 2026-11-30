import subprocess
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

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

    def test_plan_and_confirmation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            inputs = []
            for i, size in enumerate([(120, 80), (60, 40), (120, 80)]):
                path = root / f"{i}.png"
                Image.new("RGB", size, ("red", "green", "blue")[i]).save(path)
                inputs.append(str(path))
            out = root / "out.png"
            cmd = [sys.executable, str(SCRIPT), *inputs, "--crops",
                   "full,25:40,60:80", "-o", str(out)]
            subprocess.run(cmd + ["--plan"], check=True, capture_output=True)
            self.assertFalse(out.exists())
            subprocess.run(cmd + ["--confirm-order"], input=b"no\n",
                           check=True, capture_output=True)
            self.assertFalse(out.exists())
            # EOF cannot bypass confirmation.
            subprocess.run(cmd + ["--confirm-order"], input=b"",
                           check=True, capture_output=True)
            self.assertFalse(out.exists())
            subprocess.run(cmd + ["--confirm-order"], input=b"yes\n",
                           check=True, capture_output=True)
            with Image.open(out) as im:
                self.assertEqual(im.size, (120, 130))
                self.assertEqual(im.getpixel((0, 80)), (0, 128, 0))
                self.assertEqual(im.getpixel((0, 110)), (0, 0, 255))

    @unittest.skipUnless(shutil.which("tesseract"), "Tesseract not installed")
    def test_auto_plan_confirm_and_fail_closed(self):
        languages = subprocess.run(["tesseract", "--list-langs"], capture_output=True,
                                   text=True, check=True).stdout.splitlines()
        if "eng" not in languages:
            self.skipTest("English OCR data not installed")
        try:
            font = ImageFont.truetype("DejaVuSans.ttf", 36)
        except OSError:
            try:
                font = ImageFont.load_default(size=36)
            except TypeError:
                self.skipTest("Suitable test font not installed")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            inputs = []
            for i, line in enumerate(("First subtitle line", "Second subtitle line")):
                path = root / f"{i}.png"
                im = Image.new("RGB", (800, 450), "black")
                draw = ImageDraw.Draw(im)
                draw.rectangle((0, 36, 799, 413), fill=(50, 70, 100))
                draw.text((400, 365), line, fill="white", font=font, anchor="mm",
                          stroke_width=1, stroke_fill="black")
                im.save(path)
                inputs.append(str(path))
            out = root / "out.png"
            cmd = [sys.executable, str(SCRIPT), *inputs, "--auto", "--ocr-lang",
                   "eng", "-o", str(out)]
            subprocess.run(cmd + ["--plan"], check=True, capture_output=True)
            self.assertFalse(out.exists())
            subprocess.run(cmd, input=b"no\n", check=True, capture_output=True)
            self.assertFalse(out.exists())
            subprocess.run(cmd, input=b"yes\n", check=True, capture_output=True)
            with Image.open(out) as im:
                self.assertEqual(im.width, 800)
                self.assertGreater(im.height, 378)
                self.assertLess(im.height, 900)
            blank = root / "blank.png"
            Image.new("RGB", (800, 450), "black").save(blank)
            failed = root / "failed.png"
            result = subprocess.run([sys.executable, str(SCRIPT), inputs[0],
                                     str(blank), "--auto", "--ocr-lang", "eng",
                                     "-o", str(failed)], input=b"yes\n",
                                    capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(failed.exists())

    def test_invalid_input(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "only.png"], capture_output=True)
        self.assertNotEqual(result.returncode, 0)

if __name__ == "__main__":
    unittest.main()
