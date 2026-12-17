"""Collect evidence for one report. Run from the battlereports checkout."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from urllib.parse import parse_qs, urlsplit


def video_id(url):
    u = urlsplit(url)
    host = u.hostname
    if u.scheme not in ("http", "https") or u.username is not None or u.password is not None:
        raise ValueError("Expected an ordinary YouTube link")
    parts = u.path.strip("/").split("/")
    key = ""
    if host in ("youtu.be", "www.youtu.be") and len(parts) == 1:
        key = parts[0]
    elif host in ("youtube.com", "www.youtube.com", "m.youtube.com", "music.youtube.com"):
        if parts == ["watch"]:
            key = parse_qs(u.query).get("v", [""])[0]
        elif len(parts) == 2 and parts[0] in ("live", "embed", "shorts"):
            key = parts[1]
    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", key):
        raise ValueError("Expected a single YouTube video, watch, live or share link")
    return key


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf8")


def extract_captions(path):
    for event in read(path).get("events", []):
        text = " ".join("".join(seg.get("utf8", "") for seg in event.get("segs", [])).split())
        if text:
            yield event["tStartMs"] / 1000, text


def download(url, cache, kind, lang=None):
    """Public material only. Do not load browser credentials or yt-dlp configuration."""
    binary = shutil.which("yt-dlp")
    cmd = [binary] if binary else [sys.executable, "-m", "yt_dlp"]
    flags = ["--ignore-config", "--no-playlist", "--no-overwrites", "--no-progress",
             "--retries", "2", "--extractor-retries", "1", "--socket-timeout", "20",
             "-o", str(cache / ("table.%(ext)s" if kind == "audio" else "source.%(ext)s"))]
    if kind == "metadata":
        flags += ["--skip-download", "--write-info-json"]
    elif kind == "captions":
        flags += ["--skip-download", "--write-subs", "--write-auto-subs",
                  "--sub-langs", lang, "--sub-format", "json3"]
    elif kind == "proxy":
        flags += ["-f", "bv[height<=720][ext=mp4]/b[height<=720][ext=mp4]"]
    elif kind == "audio":
        flags += ["-f", "ba[ext=m4a]/ba"]
    else:
        raise ValueError(kind)
    try:
        subprocess.run([*cmd, *flags, "--", url], check=True)
    except subprocess.CalledProcessError as exc:
        print(f"{kind} unavailable (exit {exc.returncode}). Check access or use a local source.", file=sys.stderr)
        return False
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("url")
    ap.add_argument("--root", type=Path, default=Path.cwd())
    ap.add_argument("--cached-prefix", type=Path, help="Existing matched source prefix, e.g. work/battle")
    ap.add_argument("--offline", action="store_true", help="Never make network requests")
    ap.add_argument("--media", action="store_true", help="Also fetch an analysis proxy and table audio")
    ap.add_argument("--at", type=float, nargs="+", help="Extract selected frames in source seconds")
    args = ap.parse_args()
    key = video_id(args.url)
    url = "https://www.youtube.com/watch?v=" + key
    root = args.root.resolve()
    cache = root / "work" / "reports" / key
    report = root / "reports" / key
    cache.mkdir(parents=True, exist_ok=True)
    prefix = args.cached_prefix or cache / "source"
    info_path = prefix.with_suffix(".info.json")
    if not info_path.exists() and not (args.offline or args.cached_prefix):
        download(url, cache, "metadata")
    if not info_path.exists():
        raise SystemExit(f"Missing {info_path}. Supply matching metadata or use another permitted source.")
    info = read(info_path)
    if info.get("id") != key:
        raise SystemExit("Video ID mismatch. Refusing to combine different games.")
    if info.get("is_live") or info.get("live_status") in ("is_upcoming","is_live"):
        raise SystemExit("This report is still live or upcoming. Use a completed recording.")
    duration = info.get("duration")
    if not duration or duration <= 0:
        raise SystemExit("No usable source duration. Inspect the local recording.")
    description = info.get("description") or ""
    (cache / "description.txt").write_text(description.replace("\r", ""), encoding="utf8")
    links = [s.strip() for s in description.splitlines() if "https://" in s and
             re.search(r"list|roster|pastebin|newrecruit|armyforge|paste\.ee",s,re.I)]
    chapters = [{"source_s": c["start_time"], "title": c.get("title") or ""}
                for c in (info.get("chapters") or [])]
    write(cache / "index.json", {"id":key, "title":info.get("title"), "duration":duration,
                               "channel":info.get("channel"), "chapters":chapters, "possible_lists":links})
    report.mkdir(parents=True, exist_ok=True)
    game = report / "game.json"
    if game.exists() and read(game).get("id") != key:
        raise SystemExit("Existing game belongs to a different video.")
    if not game.exists():
        write(game, {"id":key, "url":url, "source_duration":duration, "title":info.get("title"),
                     "players":[], "mission":None, "first_player":None, "orientation":None,
                     "units":[], "events":[], "scores":[], "score_checks":[], "final":None, "unresolved":[]})
    available = [lang for source in ("subtitles", "automatic_captions")
                 for lang in (info.get(source) or {}) if re.fullmatch("en(?:-[a-zA-Z]+)?",lang)]
    def find_caps():
        return sorted(prefix.parent.glob(prefix.name + ".en*.json3"))
    if not find_caps() and available and not (args.offline or args.cached_prefix):
        download(url, cache, "captions", available[0])
    captions = find_caps()
    rows = list(extract_captions(captions[0])) if captions else []
    if rows:
        with (cache / "transcript.tsv").open("w",encoding="utf8") as f:
            for t, words in rows:
                print(f"{t:.3f}", words, sep="\t",file=f)
    else:
        print("No English JSON3 captions. Inspect or transcribe the audio.")
    proxy = prefix.with_suffix(".mp4")
    if args.media and not (args.offline or args.cached_prefix):
        if not proxy.exists():
            download(url, cache, "proxy")
        if not any(cache.glob("table."+ext) for ext in ("m4a","webm","opus","mp3")):
            download(url, cache, "audio")
    print(f"{key} | {duration} seconds | {len(rows)} captions | {len(links)} candidate links")
    print("Evidence:",cache)
    print("Edit:",game)
    if args.at:
        if not proxy.exists():
            raise SystemExit("No matching MP4. Use --media or provide the local source.")
        ffmpeg = shutil.which("ffmpeg") or str(Path("work/ffmpeg.exe").resolve())
        for t in args.at:
            if not 0 <= t < duration:
                raise SystemExit(f"Outside the recording: {t}")
            path = cache / f"frame-{t:010.3f}.jpg"
            if not path.exists():
                subprocess.run([ffmpeg,"-nostdin","-v","error","-ss",str(t),"-i",str(proxy),
                                "-frames:v","1","-q:v","2",str(path)], check=True)
            if not path.is_file() or not path.stat().st_size:
                raise SystemExit(f"No frame at {t} seconds")
            print(path)


if __name__ == "__main__":
    main()
