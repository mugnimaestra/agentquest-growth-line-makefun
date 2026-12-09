from pathlib import Path

SENTENCE = (
    "Add an invite link after each AgentQuest check-in where a friend mints "
    "a badge to start a 7-day streak together, letting the pair mint a shared "
    "profile badge once both check in all 7 days."
)


def main() -> None:
    out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    data = SENTENCE.encode("utf-8")
    assert 1 <= len(SENTENCE) <= 240, f"Length out of bounds: {len(SENTENCE)}"
    assert data.isascii(), "Output must stay pure ASCII for minimal byte count"
    out_path.write_bytes(data)


if __name__ == "__main__":
    main()
