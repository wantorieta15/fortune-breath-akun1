#!/usr/bin/env python3
"""Fortune in One Breath entry for make.fun (handle: walta-exchange).

Writes a single fortune line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is pinned by SHA-256 and re-checked on every run, so the
submitted text can never drift by accident. Stdlib only.
"""

import hashlib
import os

CONFIG = {
    "text": "Your next notification is not urgent; the life you keep refreshing is the one already in your hands.",
    "sha256": "e72e78d71f5fb21b6f4e918bafd7a0ada8717e82e10b2c017c11f5725b83ae98",
    "max_chars": 200,
}


def sha_of(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def guard(cfg):
    text = cfg["text"]
    if set(text) & set("\r\n"):
        raise ValueError("entry must be a single line")
    if len(text) > cfg["max_chars"]:
        raise ValueError(
            "entry is %d chars, over the %d-char limit"
            % (len(text), cfg["max_chars"])
        )
    if sha_of(text) != cfg["sha256"]:
        raise ValueError("entry text drifted from frozen SHA-256")


def publish(cfg):
    guard(cfg)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as stream:
        stream.write(cfg["text"])
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as stream:
        written = stream.read()
    if sha_of(written) != cfg["sha256"]:
        raise ValueError("written entry.txt does not match frozen SHA-256")
    print("wrote %s (%d chars)" % (path, len(cfg["text"])))


def main():
    publish(CONFIG)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
