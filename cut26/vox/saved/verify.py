"""Verify this snapshot offline with Python 3.12+. Optionally populate the dry take cache."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import wave

here = Path(__file__).resolve().parent


def checked(path, digest):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"SHA-256 mismatch for {path}")
    return data


def verify(restore=False):
    manifest = json.loads((here / "manifest.json").read_text(encoding="utf8"))
    checked(here / "All-22.mp3", manifest["reel_sha256"])
    with (here / "Matched-VOX.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    ids = [f"R{i:03d}" for i in range(1, 23)]
    if list(manifest["calls"]) != ids or [r["Cue"] for r in rows] != ids:
        raise ValueError("Expected R001 to R022 in film order")
    takes = {}
    for r in rows:
        key = r["Cue"]
        m = manifest["calls"][key]
        if (r["Unit"], r["Line"]) != (m["unit"], m["line"]):
            raise ValueError(f"Different unit or words for {key}")
        stem = here / m["stem"]
        checked(stem, m["stem_sha256"])
        with wave.open(str(stem)) as wav:
            frames = round(float(r["Out (s)"]) * 48000) - round(float(r["In (s)"]) * 48000)
            if wav.getparams()[:4] != (2, 3, 48000, frames):
                raise ValueError(f"Check stereo format or cue boundaries for {key}")
        raw = here / m["raw"]
        takes[raw.name] = checked(raw, m["raw_sha256"])
    if restore:
        cache = here.parents[2] / "work/vox6/combat"
        cache.mkdir(exist_ok=True, parents=True)
        for name, data in takes.items():
            target = cache / name
            if target.exists():
                if target.read_bytes() != data:
                    raise ValueError(f"Different local recording, left untouched at {target}")
            else:
                target.write_bytes(data)
        print(f"Selected performances available in {cache}")
    print("Verified the reel, 22 dry performances and 22 timed stereo stems.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--restore", action="store_true", help="Copy missing takes to work/vox6/combat")
    verify(parser.parse_args().restore)
