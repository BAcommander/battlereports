"""Check render exclusions and inventory staged media before a Git handoff."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
MEDIA = {".mp4", ".webm", ".mov", ".mkv", ".m4v", ".avi", ".wav", ".flac",
         ".aac", ".m4a", ".mp3", ".ogg", ".opus", ".zip", ".bundle"}


def git(*args, data=None, exits=(0,)):
    proc = subprocess.run(["git", *args], cwd=ROOT, input=data, stdout=subprocess.PIPE)
    if proc.returncode not in exits:
        raise RuntimeError("Git failed during " + args[0])
    return proc.stdout.decode("utf8").rstrip("\0")


def ignored(paths):
    if not paths:
        return set()
    data = ("\0".join(sorted(paths)) + "\0").encode("utf8")
    result = git("check-ignore", "--no-index", "--stdin", "-z", data=data, exits=(0, 1))
    return set(result.split("\0")) if result else set()


def main():
    examples = {"review/Replay.mp4", "score21/v2/listen/Cut21-Score-Audition.mp4",
                "cut26/review/Sawyer-Six-Minutes-720p.mp4", "cut26/review/Sawyer-Full.mp4"}
    for folder in ("cut27", "cut28", "reports/example/cut03"):
        examples.update(folder + "/review/" + n for n in
                        ["Preview.mp4", "Highlights.mp4", "Pilot.mp3", "Alternate.m4a", "Mix.wav"])
        examples.add(folder + "/Pilot-Review.zip")
    for cut in range(2, 25):
        examples.add(f"cut{cut:02}/review/Review-720p.mp4")
    missing = examples - ignored(examples)
    staged = {p for p in git("diff", "--cached", "--name-only", "--no-renames",
                             "--diff-filter=AMT", "-z").split("\0")
              if Path(p).suffix.lower() in MEDIA}
    changes = ignored(staged)
    for p in sorted(staged):
        size = int(git("cat-file", "-s", ":" + p))
        print(f"{size / 1e6:9.2f} MB  {p}")
        if size >= 100 * 1024 * 1024:
            changes.add(p)
    if missing or changes:
        for p in sorted(missing):
            print("Expected local-only path is exposed:", p, file=sys.stderr)
        for p in sorted(changes):
            print("Check ignored or oversized staged media:", p, file=sys.stderr)
        return 1
    print(f"Checked {len(examples)} render exclusions. Review {len(staged)} staged media files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
