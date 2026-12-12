"""Use the frozen NASA range reader with a minimum standard ZIP trailer."""

from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parents[1]


if __name__ == "__main__":
    main = runpy.run_path(str(ROOT / "I-0045" / "nasa_directory.py"))["main"]
    main.__globals__["TAIL"] = 22
    main()
