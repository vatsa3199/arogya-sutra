"""Generate index.html: run ``python3 build.py`` after editing anything."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from arogya.build import main  # noqa: E402

if __name__ == "__main__":
    main()
