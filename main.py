import os
from pathlib import Path

ENTRY = "3:04am. The good cheese is behind the kale, where you said your brother never looks. He found it at 2:58. He says thanks for the hiding place."


def output_path():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        target = Path(configured)
        return target if configured.endswith(".txt") else target / "entry.txt"
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        probe = preferred.parent / ".write-test"
        probe.touch()
        probe.unlink()
        return preferred
    except OSError:
        return Path("./output/entry.txt")


def main():
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
