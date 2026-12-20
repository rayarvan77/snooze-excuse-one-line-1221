"""One sentence to an alarm clock, begging for five more minutes.

The joke is a dream about waking up on time: the sleeper asks for extra
sleep purely to learn how that unlikely story ends.
"""

LINE = (
    "Please, alarm, five more minutes - my dream just reached the part "
    "where I finally wake up on time, and I have to see how it ends."
)


def main() -> None:
    import os
    from pathlib import Path

    assert 1 <= len(LINE) <= 200, len(LINE)
    target = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
