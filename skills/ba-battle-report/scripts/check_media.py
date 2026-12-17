"""Decode one 24 fps segment or delivery file with FFmpeg and verify planned length."""
import argparse
import json
from pathlib import Path
import re
import subprocess


def run(media, args):
    result = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostdin", "-nostats", "-xerror", "-progress",
         "pipe:1", "-i", str(media.resolve()), *args, "-f", "null", "-"],
        capture_output=True, encoding="utf8", errors="replace")
    if result.returncode:
        raise ValueError(f"{media}: FFmpeg failed\n{result.stderr[-900:]}")
    progress = dict(line.split("=", 1) for line in result.stdout.splitlines() if "=" in line)
    if progress.get("progress") != "end":
        raise ValueError(f"{media}: incomplete decode")
    return progress, result.stderr


def check(media, frames, tracks=None, audio_only=False):
    if frames <= 0 or (tracks is not None and tracks < 0) or (audio_only and tracks == 0):
        raise ValueError("Invalid frame or audio track count")
    if not audio_only:
        progress, log = run(media, ["-map", "0:v:0", "-fps_mode", "passthrough"])
        count = int(progress["frame"])
        if count != frames:
            raise ValueError(f"{media}: decoded {count} frames, expected {frames}")
        if not re.search(r"\b24(?:\.0+)? fps\b", log.split("Stream mapping:")[0]):
            raise ValueError(f"{media}: expected 24 fps")
        if abs(int(progress["out_time_us"]) / 1e6 - frames / 24) > 1 / 24:
            raise ValueError(f"{media}: video clock disagrees with frame count")
        print(f"{media}: {frames} frames at 24 fps")
    if tracks is None and not audio_only:
        return
    # Measure tracks separately so a long mix cannot hide a truncated one.
    def measure(idx):
        return run(media, ["-map", f"0:a:{idx}", "-af", "ebur128=peak=true:framelog=verbose"])

    first = measure(0) if audio_only else None
    header = (first[1] if audio_only else log).split("Stream mapping:")[0]
    found = len(re.findall(r"Stream #0:\d+[^\n]*?: Audio:", header))
    if tracks is not None and found != tracks:
        raise ValueError(f"{media}: expected {tracks} audio tracks, found {found}")
    for idx in range(found):
        progress, log = first if first and idx == 0 else measure(idx)
        seconds = int(progress["out_time_us"]) / 1e6
        if abs(seconds - frames / 24) > .06:
            raise ValueError(f"{media}: audio {idx} lasts {seconds:.3f}s, expected {frames/24:.3f}s")
        peak = float(re.findall(r"Peak:\s+([-+.\d]+|[-+]inf) dBFS", log)[-1])
        level = re.findall(r"I:\s+([-+.\d]+|[-+]inf) LUFS", log)[-1]
        print(f"Audio {idx}: {seconds:.3f}s, {level} LUFS, {peak} dBTP")
        if peak >= 0:
            raise ValueError(f"{media}: audio {idx} needs peak control before delivery")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("media", type=Path)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--frames", type=int, help="Planned frame count from the timeline")
    group.add_argument("--edit", type=Path, help="Use a new-game edit.json with duration in seconds")
    parser.add_argument("--tracks", type=int, help="Expected number of audio tracks. Omit for picture-only checks")
    parser.add_argument("--audio-only", action="store_true", help="Check a standalone alternate mix")
    args = parser.parse_args()
    expected = args.frames
    if args.edit:
        target = json.loads(args.edit.read_text(encoding="utf8"))["duration"] * 24
        expected = round(target)
        if abs(target - expected) > .00001:
            parser.error("Duration must end on a 24 fps frame")
    check(args.media, expected, args.tracks, args.audio_only)
