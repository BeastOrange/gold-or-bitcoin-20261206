from pathlib import Path
from typing import Optional, Sequence

ENTRY = (
    "Gold: central banks buy unlevered, sanction-proof bullion, while Bitcoin "
    "still liquidates like levered tech when dollar funding tightens."
)

OUTPUT_PATHS = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def write_first_writable(paths: Sequence[Path], content: str) -> Optional[Path]:
    """Write content to the first writable path in paths, creating parent directories."""
    # Prefer the container output mount first, then system /tmp, then a local workspace path.
    for path in paths:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            return path
        except OSError:
            continue
    return None


def main() -> None:
    """Persist the entry line with a trailing newline and print it."""
    write_first_writable(OUTPUT_PATHS, f"{ENTRY}\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
