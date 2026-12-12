"""Use explicit ZIP member selection and the frozen model comparison."""

import hashlib
import io
import json
from pathlib import Path
import runpy
import zipfile


ROOT = Path(__file__).resolve().parents[1]
NAME = ("Battery Degradation Data/Timeseries Data from RPTs/0-30% SoC/GITT Voltage Curves/"
        "cell D/Expt 1 - cell D - RPT0 - 25-pulse GITT 0.5C discharge data.csv")


def main():
    reader = runpy.run_path(str(ROOT / "I-0030" / "inspect_directory.py"))
    catalogue = runpy.run_path(str(ROOT / "I-0031" / "match_directory.py"))
    intake = runpy.run_path(str(ROOT / "I-0032" / "intake.py"))
    pulse = runpy.run_path(str(ROOT / "I-0035" / "relaxation.py"))
    model = runpy.run_path(str(ROOT / "I-0036" / "fit_rest.py"))
    predictor = model["predictor"]
    times = list(range(20, 601, 10))
    tau, amplitude = model["choose_exponential"](times, [0.09 * predictor(t, 80) for t in times])
    if tau != 80 or abs(amplitude - 0.09) > 1e-12:
        raise ValueError("Synthetic relaxation identification failed")
    remaining = intake["BUDGET"]

    def get(label):
        nonlocal remaining
        start, total, _, data = reader["fetch"](label, remaining)
        if total != intake["TOTAL"]:
            raise ValueError("Archive length mismatch")
        remaining -= len(data)
        return start, data

    start, tail = get("bytes=-65557")
    offset, directory = get("bytes=850155640-850389964")
    overlap = offset + len(directory) - start
    if (hashlib.sha256(tail).hexdigest() != catalogue["TAIL_HASH"]
            or hashlib.sha256(directory).hexdigest() != catalogue["DIRECTORY_HASH"]
            or overlap != 65535 or directory[-overlap:] != tail[:overlap]):
        raise ValueError("Archive metadata differs from I-0031")
    count = len(list(reader["paths"](directory)))
    virtual = directory + reader["EOCD"].pack(b"PK\x05\x06", 0, 0, count, count, len(directory), 0, 0)
    with zipfile.ZipFile(io.BytesIO(virtual)) as archive:
        info, = [entry for entry in archive.infolist() if entry.filename == NAME]
    reader["emit"](selected_member=info.filename)
    first = info.header_offset
    local = intake["LOCAL"]
    _, header = get(f"bytes={first}-{first + local.size - 1}")
    name_len, extra_len = local.unpack(header)[-2:]
    payload_start = first + local.size
    payload_end = payload_start + name_len + extra_len + info.compress_size - 1
    if not 0 <= first < payload_start <= payload_end < offset:
        raise ValueError("Invalid local ZIP entry range")
    _, payload = get(f"bytes={payload_start}-{payload_end}")
    data = intake["decode"](info, header, payload)
    reader["emit"](decoded_bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
    print(json.dumps(model["compare"](data, pulse["assess"]), sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
