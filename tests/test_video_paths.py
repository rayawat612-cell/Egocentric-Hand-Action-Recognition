"""New tests for the portable video indexer."""
import tempfile
import unittest
from pathlib import Path
from src.video_paths import collect_video_paths


class VideoPathsTests(unittest.TestCase):
    def test_nested_paths_and_extensions(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "screw").mkdir()
            (root / "screw" / "clip.MP4").touch()
            (root / "lift.mp4").touch()
            (root / "notes.txt").touch()
            self.assertEqual(collect_video_paths(root), ["lift.mp4", "screw/clip.MP4"])

    def test_empty_folder(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(collect_video_paths(Path(directory)), [])

    def test_invalid_folder(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(NotADirectoryError):
                collect_video_paths(Path(directory) / "missing")


if __name__ == "__main__":
    unittest.main()
