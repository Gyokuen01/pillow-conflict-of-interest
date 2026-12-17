import os

LINE = (
    "You keep crying into me about him, then texting him "
    "from on top of me, which feels like a conflict of interest."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
