import json, tempfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import preferencekitchen

class PreferenceKitchenTests(unittest.TestCase):
    def test_pair_stores_draft_and_choice(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "pairs.jsonl"
            preferencekitchen.on_edit(path, "summary", "long draft", "short")
            row = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(row["chosen"], "short")
            self.assertEqual(row["draft"], "long draft")

    def test_unchanged_text_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                preferencekitchen.on_edit(Path(tmp) / "pairs.jsonl", "summary", "same", "same")

    def test_blank_task_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                preferencekitchen.on_edit(Path(tmp) / "pairs.jsonl", " ", "a", "b")

    def test_whitespace_only_change_is_kept(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "pairs.jsonl"
            row = preferencekitchen.on_edit(path, "summary", "same", "same ")
            self.assertEqual(row["chosen"], "same ")

if __name__ == "__main__":
    unittest.main()
