"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single diary sentence to /output/entry.txt.
One sentence, 136 bytes, UTF-8. The line is a machine's flat, precise
observation of one real habit: prompt-shopping across two chats until the
answer matches what the boss already wanted, then blaming the first chat.
"""

import os

LINE = (
    "He keeps a second chat open and asks the same question until I give "
    "the answer he already wanted, then tells the first chat I was wrong."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
