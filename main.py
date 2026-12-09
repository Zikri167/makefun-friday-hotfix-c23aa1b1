"""Write the one-line Friday hotfix commit subject to the output file."""

from pathlib import Path

# Assemble the subject from its verb, fault, and Friday-evening timestamp.
_PARTS = ("Stop", "double-charging", "cards", "at", "16:58", "on", "Friday")
ENTRY = " ".join(_PARTS)


def _write(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((ENTRY + "\n").encode("utf-8"))


def main():
    try:
        _write(Path("/output/entry.txt"))
    except OSError:
        _write(Path("output/entry.txt"))


if __name__ == "__main__":
    main()
