#!/usr/bin/env python3
"""Local gate check: size, JPEG wholeness, dimensions, copy fidelity."""
import importlib.util
import struct
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("entry_main", HERE / "main.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

data = (HERE / "entry.jpg").read_bytes()
assert len(data) <= 1_048_576, len(data)
assert data.startswith(b"\xff\xd8\xff") and data.endswith(b"\xff\xd9")

# Parse JPEG SOF0 for dimensions (stdlib only, no PIL in the grader).
i = 2
dims = None
while i < len(data) - 9:
    assert data[i] == 0xFF
    marker = data[i + 1]
    if marker in (0xC0, 0xC1, 0xC2):
        h, w = struct.unpack(">HH", data[i + 5 : i + 9])
        dims = (w, h)
        break
    length = struct.unpack(">H", data[i + 2 : i + 4])[0]
    i += 2 + length
assert dims == (1024, 1024), dims

with tempfile.TemporaryDirectory() as td:
    mod.DEST = Path(td) / "entry.png"
    mod.main()
    out = mod.DEST.read_bytes()
    assert out == data
    mod.main()  # idempotent second run, like the grader's two runs
    assert mod.DEST.read_bytes() == data

print(f"OK: {dims[0]}x{dims[1]} JPEG, {len(data)} bytes, copy faithful x2")
