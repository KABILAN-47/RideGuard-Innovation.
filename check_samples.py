"""Verify RideGuard samples or replay their recorded labels offline."""
import argparse
import csv
import hashlib
from pathlib import Path
import struct

ROOT = Path(__file__).resolve().parent
CLASSES = {"no_person", "no_helmet", "helmet"}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", action="store_true", help="Compare recorded labels with manual labels")
    args = parser.parse_args()
    with (ROOT / "labels.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 3 or {r["expected"] for r in rows} != CLASSES:
        raise SystemExit("Expected one example of each class.")
    for row in rows:
        path = ROOT / row["file"]
        if path.parent != ROOT / "images" / row["expected"] or row["original_display"] not in CLASSES:
            raise SystemExit("Invalid label or path")
        data = path.read_bytes()
        if (data[:8] != b"\x89PNG\r\n\x1a\n" or data[16:24] != struct.pack(">II", 224, 224)
                or hashlib.sha256(data).hexdigest() != row["sha256"]):
            raise SystemExit(f"Unexpected file contents: {path.name}")
    print("Verified 3 PNGs, 224 x 224 pixels each.")
    if args.replay:
        print("Recorded labels only. No inference or hardware control.")
        for row in rows:
            status = "MATCH" if row["expected"] == row["original_display"] else "MISMATCH"
            print(f'{row["seconds"]}s  expected={row["expected"]}  recorded={row["original_display"]}  {status}')

if __name__ == "__main__":
    main()
