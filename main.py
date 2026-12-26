"""Hamster vs. Croissant: The Wordless Rescue.

One tiny hamster, one enormous croissant, one rope, no words.
The program copies the bundled picture to /output/entry.png.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "picture.jpg")
TARGET = "/output/entry.png"


def main():
    # The rescue: haul the picture out to where the judge reads it,
    # and make sure the whole croissant actually arrived.
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    size = os.path.getsize(TARGET)
    assert 0 < size <= 1_048_576, f"entry.png is {size} bytes, over the 1 MiB gate"


if __name__ == "__main__":
    main()
