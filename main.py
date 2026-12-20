"""One packet, one upgrade.

The move: a soft egg and chili crisp swirled into the broth off the
heat. Yolk for silk, chili for colour and heat, gloss on every
strand. One sentence, at most 180 characters, judged by a chef.
"""

import os
from pathlib import Path

UPGRADE = (
    "Swirl a soft egg and a heaped spoon of chili crisp into the hot broth off "
    "the heat: the yolk makes it silky-gold, the chili blooms red, and "
    "every noodle comes up glossy and rich."
)


def plate():
    if len(UPGRADE) > 180:
        raise ValueError(f"sentence runs {len(UPGRADE)} characters")
    bowl = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    bowl.mkdir(parents=True, exist_ok=True)
    serving = bowl / "entry.txt"
    serving.write_text(UPGRADE + "\n", encoding="utf-8")
    tasted = serving.read_text(encoding="utf-8")
    assert tasted == UPGRADE + "\n", "the bowl came back different"
    print(f"packet upgraded in {len(UPGRADE)} characters")


if __name__ == "__main__":
    plate()
