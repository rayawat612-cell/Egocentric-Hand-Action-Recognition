"""Portable adaptation of the original Colab video indexing utility."""
import argparse
from pathlib import Path


def collect_video_paths(dataset_path: Path) -> list[str]:
    if not dataset_path.is_dir():
        raise NotADirectoryError(dataset_path)
    return sorted(
        p.relative_to(dataset_path).as_posix()
        for p in dataset_path.rglob("*")
        if p.is_file() and p.suffix.lower() == ".mp4"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset_path", type=Path)
    parser.add_argument("--output", type=Path, default=Path("outputs/videos_info.txt"))
    args = parser.parse_args()
    if not args.dataset_path.is_dir():
        parser.error("Dataset path must be an existing directory")
    paths = collect_video_paths(args.dataset_path)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("".join(path + "\n" for path in paths), encoding="utf-8")
    print(f"Indexed {len(paths)} videos in {args.output}")


if __name__ == "__main__":
    main()
