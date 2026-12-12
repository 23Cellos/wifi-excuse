"""Write the fixed one-line Wi-Fi excuse to /output/entry.txt.

Run as ``python3 main.py``. Creates /output if needed and writes
the entry as UTF-8 with a single trailing newline. Uses only the
standard library and accesses no network.
"""

import os

# The exact entry text (112 characters). Do not edit.
TEXT = 'Sorry I dropped off the Zoom—my neighbor just renamed their Wi-Fi to "PayYourOwnBillSteve," and I need a minute.'


def main():
    # Create the output directory if it does not already exist.
    os.makedirs("/output", exist_ok=True)
    # newline="\n" keeps exactly one LF trailing newline on any platform.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
