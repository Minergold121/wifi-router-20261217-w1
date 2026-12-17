"""The router confesses.

Every night at eleven the little blinking box is asked to stream a
film, swallow three downloads and carry a video call, all while
being blamed for the buffering. Its nightly death is not a fault;
it is the only break it ever gets. This program writes that
confession to /output/entry.txt as one line, inside 280 characters.
"""

import os

CONFESSION = (
    "I fake dying at 11pm because it's the only way you'll hold me gently, "
    "unplug me, and stop asking one box to stream, download, and video-call "
    "at once."
)


def check_the_workload() -> None:
    # The grudge is specific: three jobs, one box, every single night.
    for job in ("stream", "download", "video-call"):
        assert job in CONFESSION
    assert "11pm" in CONFESSION


def let_it_speak() -> None:
    check_the_workload()
    assert CONFESSION == CONFESSION.strip()
    assert "\n" not in CONFESSION
    assert 1 <= len(CONFESSION) <= 280, len(CONFESSION)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as socket:
        socket.write(CONFESSION)


if __name__ == "__main__":
    let_it_speak()
