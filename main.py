"""Best Excuse Wins — writes one killer excuse for missing a deadline."""

ENTRY = (
    "I finished it at 2:47am, emailed it to myself as backup, "
    "and woke up to my dad replying-all to the whole company: "
    "'proud of you, champ!'."
)

assert 1 <= len(ENTRY) <= 140, f"ENTRY is {len(ENTRY)} chars, must be 1-140"
assert ENTRY.count(".") == 1, "ENTRY must be a single sentence"


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
