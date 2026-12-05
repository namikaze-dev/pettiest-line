"""One line about the pettiest thing a program ever did to a person.

Software is supposed to serve the person using it, but sometimes it
behaves like it holds a grudge instead: teasing progress, taking it
away, and then mocking the user for daring to try again. This entry
picks the classic trio of small cruelties — a frozen progress bar, a
surprise restart, and a button that refuses to be clicked — and packs
them into a single sentence, in the voice of someone who lived through it.
The program writes that sentence to /output/entry.txt, exactly as the
bounty asks.
"""

import os

# The entry line itself: one sentence, kept well under the 140-character cap.
TEXT = "The installer sat at 99% for an hour, restarted itself, then its 'Retry' button dodged my cursor every time I moved to click it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
