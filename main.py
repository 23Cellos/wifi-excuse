import os

TEXT = 'Sorry I dropped off the Zoom—my neighbor just renamed their Wi-Fi to "PayYourOwnBillSteve," and I need a minute.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
