"""What Your Phone Battery Really Thinks of You — make.fun entry.

Writes the one-line entry to /output/entry.txt when /output exists,
otherwise to ./entry.txt, with no trailing newline.
"""

import os

SENTENCE = (
    "I'm at 3% because you filmed a sunset for someone who never "
    "replied, then asked me to navigate home like I owed you rent."
)


def validate(sentence):
    if not sentence:
        raise ValueError("entry must not be empty")
    if "\n" in sentence or "\r" in sentence or "\t" in sentence:
        raise ValueError("entry must be a single line without tabs")
    for char in sentence:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("entry must not contain control characters")
    if len(sentence.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if "3%" not in sentence:
        raise ValueError('entry must mention "3%"')
    return sentence


def main():
    entry = validate(SENTENCE)
    if os.path.isdir("/output"):
        output_path = "/output/entry.txt"
    else:
        output_path = "./entry.txt"
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
