"""One-image entry for make.fun: Cutest Cat Picture Showdown.

The program copies the AI-generated picture of a tiny orange kitten
caught mid-yawn in a too-small cardboard box to /output/entry.png.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))

os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(HERE, "cat.png"), "/output/entry.png")

# Gate: whole PNG or JPEG, at most 1 MiB and 1024 by 1024 pixels.
size = os.path.getsize("/output/entry.png")
assert size <= 1_048_576, f"entry.png is {size} bytes, gate allows at most 1 MiB"
