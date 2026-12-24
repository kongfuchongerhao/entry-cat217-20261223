"""Wordless cat crime-scene comedy: entry image writer.

The artwork itself was rendered locally with PIL (a hand-drawn
1024x1024 scene: overturned bowl, paw-print trail, guilty cat
sitting dead centre of the evidence). The grader image does not
ship PIL, so the finished PNG travels with the repo as a base64
data file (entry_data.b64, one line, byte-identical to the local
render) and this module only decodes and writes it out.

Pure standard library on purpose: base64 + os are enough, and
nothing here can fail on a missing third-party package. The
write is deterministic: same data file, same entry.png bytes,
every run -- no randomness, no clock, no network.
"""

import base64
import os

# Anchor to this file's directory, not the caller's cwd: the
# grader may invoke the entry from anywhere.
HERE = os.path.dirname(os.path.abspath(__file__))
DATA_NAME = "entry_data.b64"
OUT_NAME = "entry.png"


def load_png_bytes():
    """Read the embedded base64 payload and return raw PNG bytes."""
    path = os.path.join(HERE, DATA_NAME)
    with open(path, "r", encoding="ascii") as handle:
        payload = handle.read().strip()
    png = base64.b64decode(payload)
    if not png.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry_data.b64 did not decode to a PNG")
    return png


def output_dir():
    """Grader sets MAKEFUN_OUTPUT_DIR; /output is the fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    png = load_png_bytes()
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, OUT_NAME)
    with open(target, "wb") as handle:
        handle.write(png)
    print(f"wrote {OUT_NAME} ({len(png)} bytes) to {target_dir}")


if __name__ == "__main__":
    main()
