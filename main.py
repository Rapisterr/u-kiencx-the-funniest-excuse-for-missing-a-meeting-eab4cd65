"""Write the meeting excuse line to /output/entry.txt."""

import os

LINE = "Sorry, I joined a meeting with the same name and nodded along to someone else's budget."


def main():
    # Gate: UTF-8 text of 1-150 chars; task: one sentence, at most 20 words.
    if not 1 <= len(LINE) <= 150:
        raise ValueError("line outside the 1-150 character gate")
    if len(LINE.split()) > 20:
        raise ValueError("line over the 20 word cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
