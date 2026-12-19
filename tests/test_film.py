import json
import shutil
import subprocess
import tempfile
import unittest
import wave
from pathlib import Path

from tools import film


class Workflow(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        film.init(self.base)
        self.file = self.base / "project.json"
        self.cfg = json.loads(self.file.read_text(encoding="utf-8-sig"))

    def save(self):
        self.file.write_text(json.dumps(self.cfg), encoding="utf8")

    def test_plan(self):
        with self.assertRaises(ValueError):
            film.init(self.base)
        _, rows, _, _, out, missing = film.plan(self.base)
        self.assertEqual(rows[-1], ["G02", 72, 144, 72])
        self.assertEqual(len(missing), 3)
        self.assertIn("00:00:03,250", (out / "film.srt").read_text(encoding="utf8"))
        with self.assertRaises(ValueError):
            film.render(self.base)

    def test_reject(self):
        shot = self.cfg["shots"][1]
        for bad in ({"id": "g01"}, {"id": "../a"}, {"frames": 0}, {"frames": 20},
                    {"cues": shot["cues"] * 2}):
            self.cfg["shots"][1] = {**shot, **bad}
            self.save()
            with self.assertRaises(ValueError):
                film.plan(self.base)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "Needs FFmpeg")
    def test_render(self):
        self.cfg.update(width=128, height=72)
        self.save()
        for sid, color in [("G01", "green"), ("G02", "blue")]:
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            f"color=c={color}:s=128x72:r=24:d=3", "-c:v", "libx264",
                            str(self.base / "shots" / (sid + ".mp4"))], check=True)
        with wave.open(str(self.base / "mix.wav"), "wb") as f:
            f.setparams((1, 2, 48000, 0, "NONE", "none"))
            f.writeframes(bytes(6 * 48000 * 2))
        film.render(self.base)
        self.assertTrue((self.base / "build/film.sha256").exists())
        with self.assertRaises(ValueError):
            film.render(self.base)
