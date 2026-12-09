from pathlib import Path

ENTRY = (
    "Make every badge mint create a shareable profile card inviting friends "
    "to a 7-day check-in challenge ending in their first badge, so each mint "
    "recruits users who return daily and mint their own."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
