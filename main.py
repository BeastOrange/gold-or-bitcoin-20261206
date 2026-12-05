from pathlib import Path
from typing import Optional

ENTRY = (
    "Gold: central banks buy unlevered, sanction-proof bullion, while Bitcoin "
    "still liquidates like levered tech when dollar funding tightens."
)

OUTPUT_PATHS = (
    Path("/output/entry.txt"),
    Path("/tmp/entry.txt"),
    Path("./output/entry.txt"),
)


def write_entry(line: str) -> Optional[Path]:
    """Write the entry line with a trailing newline to the first writable path."""
    payload = f"{line}\n"
    for path in OUTPUT_PATHS:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(payload, encoding="utf-8")
            return path
        except OSError:
            continue
    return None


def main() -> None:
    """Persist and print the bounty entry line."""
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
