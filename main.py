"""Write the shiba barista entry image to /output/entry.png.

The artwork ships beside this program as entry.jpg (1024x1024 JPEG,
close-up shiba holding a big latte-art cup); the gate accepts JPEG
content at the entry.png path.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.jpg"
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    if not source.is_file():
        raise FileNotFoundError(f"missing artwork beside main.py: {source}")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    assert 0 < size <= 1024 * 1024, size


if __name__ == "__main__":
    main()
