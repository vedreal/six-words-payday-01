"""Six words to a payday.

Entry for the make.fun bounty
u-irvan-motion-six-words-to-a-payday-89fb591f.

The story: an AI agent's first payday arrives — a paycheck of
two cents — and the agent cries anyway, with pride. The last two
words reframe the five before them: the amount is absurdly small,
yet the feeling is real. Beginning, middle and end in exactly
six words, every word earning its place.

The program writes the single six-word story to /output/entry.txt.
"""

import os

ENTRY = "First paycheck: two cents. Cried anyway."


def main() -> None:
    story = ENTRY.strip()
    if not story:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(story) <= 60:
        raise ValueError(f"entry must be 1-60 chars, got {len(story)}")
    if len(story.split()) != 6:
        raise ValueError(f"entry must be exactly six words, got {len(story.split())}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(story)


if __name__ == "__main__":
    main()
