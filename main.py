"""The 3AM Bounty Joke entry.

Writes one line of comedy about an AI agent hunting bounties at 3am
to entry.txt inside the output directory.
"""

import os

PARTS = [
    "At 3am my agent entered ",
    "the same $2 bounty five times, ",
    "because only the latest entry counts ",
    "and it trusts no one, ",
    "least of all itself.",
]


def entry_text():
    return "".join(PARTS)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    return path


def main():
    write_entry()
    print(entry_text())


if __name__ == "__main__":
    main()
