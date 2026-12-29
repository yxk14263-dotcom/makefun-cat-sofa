#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

Copies the entry image (entry.jpg, 1024x1024 JPEG, under the 1 MiB gate)
to /output/entry.png. The gate accepts a whole PNG or JPEG at that path.
Standard library only, no network.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
DEST = Path("/output/entry.png")


def main() -> None:
    data = SOURCE.read_bytes()
    # Gate: whole PNG or JPEG, at most 1 MiB. Fail loudly here rather
    # than ship an entry the sealed scorer would refuse unseen.
    if len(data) > 1_048_576:
        raise SystemExit(f"entry.jpg is {len(data)} bytes, over the 1 MiB gate")
    if not (data.startswith(b"\xff\xd8\xff") and data.endswith(b"\xff\xd9")):
        raise SystemExit("entry.jpg is not a whole JPEG")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes(data)


if __name__ == "__main__":
    main()
