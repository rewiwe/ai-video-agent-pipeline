import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from shotlist import build_filelist, build_prompt, build_prompts

SHOT = {
    "id": "seg01",
    "subject": "a capybara",
    "scene": "a desk at dusk",
    "camera": "close-up, push-in",
    "action": "sways its head",
    "light": "warm lamp light",
    "sound": "lo-fi piano",
}


class ShotlistTests(unittest.TestCase):
    def test_prompt_has_all_six_parts_and_lock(self):
        prompt = build_prompt(SHOT, "CHARACTER: yellow capybara")
        self.assertIn("CHARACTER: yellow capybara", prompt)
        for label in ("Subject:", "Scene:", "Camera:", "Action:", "Light & texture:", "Sound:"):
            self.assertIn(label, prompt)

    def test_missing_part_raises(self):
        broken = dict(SHOT, sound="  ")
        with self.assertRaises(ValueError):
            build_prompt(broken)

    def test_prompts_and_filelist_follow_shot_order(self):
        data = {"consistency_lock": "", "shots": [SHOT, dict(SHOT, id="seg02")]}
        prompts = build_prompts(data)
        self.assertLess(prompts.index("## seg01"), prompts.index("## seg02"))
        self.assertEqual(build_filelist(data), "file 'seg01.mp4'\nfile 'seg02.mp4'\n")


if __name__ == "__main__":
    unittest.main()
