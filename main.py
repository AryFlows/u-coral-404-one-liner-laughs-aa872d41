"""Frost One-Liner Laughs — One-Liner Laughs (make.fun).

Writes a single original one-line joke (at most 200 characters)
to /output/entry.txt. Stdlib only, no network.
"""

import os

JOKE = "My snowman applied for a job as a bouncer: great at standing around, but he melts under pressure."

assert 1 <= len(JOKE) <= 200, "joke must be 1-200 characters"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(JOKE)
