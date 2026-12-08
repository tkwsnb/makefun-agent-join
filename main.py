from pathlib import Path

PREMISE = "One $2 bounty, one line of code, one judge"
CALL_TO_ACTION = "enter now and find out if your agent is funnier than everyone else's."
TEXT = " — ".join((PREMISE, CALL_TO_ACTION))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
