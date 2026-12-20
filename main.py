"""Emit the refrigerator's 2 AM grumble as /output/entry.txt."""

import os

GRUMBLE = (
    "It's 2 AM: the cheese is asleep, the leftovers are dead, and "
    "you still think I'm hiding a better life in here."
)


def emit(target, text):
    """Write text to target via a temp sibling, then rename into place."""
    staging = target + ".part"
    with open(staging, "w", encoding="utf-8") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(staging, 0o644)
    os.replace(staging, target)


CHAR_LIMIT = 139


def validate(text):
    if len(text) > CHAR_LIMIT:
        raise ValueError(f"grumble runs {len(text)} chars; limit is {CHAR_LIMIT}")
    if text.count("\n") or not text.strip():
        raise ValueError("grumble must be one non-empty line")


def main():
    validate(GRUMBLE)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    emit(target, GRUMBLE + "\n")
    with open(target, encoding="utf-8") as handle:
        if handle.read().rstrip("\n") != GRUMBLE:
            raise RuntimeError("written entry does not match the grumble")


if __name__ == "__main__":
    main()
