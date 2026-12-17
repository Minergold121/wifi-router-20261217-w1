"""A tiny Python program that writes one line, a Wi-Fi router confessing why it dies every night, to /output/entry.txt.

The competition gate reads /output/entry.txt and requires UTF-8 text of
1 to 280 characters. This program writes exactly that text there,
creating the output directory first when it does not exist yet.
"""

import os

TEXT = "I fake dying at 11pm because it's the only way you'll hold me gently, unplug me, and stop asking one box to stream, download, and video-call at once."


def main() -> None:
    assert TEXT == TEXT.strip()
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
