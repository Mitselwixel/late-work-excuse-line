#!/usr/bin/env python3
"""Write one late-to-work excuse line to the make.fun output folder.

The program is deliberately tiny and deterministic: no network, no
randomness, standard library only. It writes exactly one line (well
under the 160-character limit) to entry.txt inside the output
directory, honouring MAKEFUN_OUTPUT_DIR when the grader sets it and
falling back to /output otherwise.
"""

import os
import stat
from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 my toddler hid my keys, then charged me "
    "one pancake for information he didn't even have."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")

    # The grader reads outputs as a different user, so the file must be
    # world-readable. Only the file is chmodded, never the directory.
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
