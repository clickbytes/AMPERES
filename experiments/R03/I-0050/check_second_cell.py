"""Use the existing pinned NASA intake on the next specimen."""

from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parents[1]
NAME = "RW_Skewed_High_Room_Temp_DataSet_2Post/data/Matlab/RW18.mat"


def main():
    frozen = runpy.run_path(str(ROOT / "I-0049" / "retry.py"))["main"]

    def resolve(path):
        helpers = runpy.run_path(path)
        if Path(path).name == "check_trace.py":
            helpers["NAME"] = NAME
        return helpers

    frozen.__globals__["runpy"] = type("Reader", (), {"run_path": staticmethod(resolve)})
    frozen()


if __name__ == "__main__":
    main()
