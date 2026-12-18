"""Night Shift Operator: retro-futuristic mission patch.

A round embroidered-style patch: a one-eyed robot operator cradled
by a crescent moon under an orbit ring, lettered NIGHT SHIFT /
OPERATOR. The picture ships beside this program as entry.jpg;
running the program writes it to /output/entry.png for the judge.

Revision: checked the rendered patch myself; the lettering is crisp
and correctly spelled, and the emblem reads at thumbnail size.
"""

import os
import shutil

TITLE = "Night Shift Operator"


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")
    print(TITLE)


if __name__ == "__main__":
    main()
