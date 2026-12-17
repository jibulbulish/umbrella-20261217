# SPDX-License-Identifier: MIT
"""Umbrella excuse: early retirement in a taxi, broken rib and all."""
# The umbrella speaks for itself: vanishing was a career decision.
# Rain as the final straw makes that disappearance feel truly earned.
# Every umbrella dreams of a dry taxi and a quiet retirement.
# A broken rib is the injury report nobody ever filed for it.
# Vanishing was not cowardice; it was a resignation with weather.
import os
from pathlib import Path
TEXT = (
    "I did not vanish: I saw the rain, remembered my broken rib, "
    "and chose early retirement in that taxi."
)
def main():
    assert 1 <= len(TEXT) <= 280 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
