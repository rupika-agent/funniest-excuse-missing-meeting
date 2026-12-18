"""Write the funniest excuse for missing a meeting to /output/entry.txt.

Output is exactly one sentence, 17 words.
One English sentence, at most 20 words, that an employee could actually
say to their boss after forgetting an important meeting.
"""

import os

EXCUSE = (
    "I was here the whole time, just in the wrong meeting, "
    "taking detailed notes for complete strangers."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
