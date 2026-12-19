"""The Pillow's Alibi: One Funny Line — make.fun entry.

One funny English line, at most 160 characters, spoken by the pillow
defending itself for making its owner late.
"""

import os

# Judge criteria: one funny line, max 160 chars, pillow defending itself.
MAX_CHARS = 160
MIN_CHARS = 40
REQUIRED_TOKENS = ("Your Honor,", "drooled on me", "hostage, not the accomplice")

ENTRY = (
    "Your Honor, I didn't keep him asleep — he drooled on me for eight "
    "hours straight. I was the hostage, not the accomplice."
)


def check_entry(text):
    # One single line.
    assert "\n" not in text, "entry must be one line"
    # At most 160 characters.
    assert len(text) <= 160, f"entry is {len(text)} chars, over the 160 cap"
    assert len(text) >= 40, "entry is too short to land a punchline"
    # The pillow is speaking in its own defence, courtroom-style.
    assert text.startswith("Your Honor,"), "pillow should address the court"
    assert "drooled on me" in text, "needs the pillow-specific detail"
    assert "hostage, not the accomplice" in text, "needs the punchline flip"
    # Plain ASCII apart from the em dash; no stray markup.
    assert "<" not in text and ">" not in text and "#" not in text


def main():
    check_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
