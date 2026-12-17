"""Export the effective Cut 05 script and cue list. Audio transfer stays in ignored work/."""
import argparse
import csv
import io
import os
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

from timeline import (calls, captions_at, cards, comms, duration, groups, live,
                      portraits, root, rows, slots, tc, work)
from soundtrack import air, events, music


def when(seconds):
    ms = round(seconds * 1000)
    return f"{ms // 60000:02}:{ms // 1000 % 60:02}.{ms % 1000:03}"


def source(seconds):
    return f"[{tc(seconds)}](https://www.youtube.com/watch?v=OsyarzuMzEA&t={int(seconds)}s)"


def plan():
    lines = [
        "# Cut 05 · complete edit plan",
        "",
        "[Start here on another PC](../PLAN.md) · [Player](review/Review.html) · "
        "[Audio cues](audio-cues.csv) · [Rebuild](README.md#rebuild-on-windows)",
        "",
        "This is the delivered edit. It contains spoilers. Scene numbers are the zero-based "
        "render indices. Times use film minutes, seconds and milliseconds. Source links seek "
        "the original broadcast near each passage. The unit voices are dramatised. "
        "Only the entries labelled **Table** use the players’ microphones.",
        "",
        "Run `python cut05/handoff.py --write` after changing the timeline. "
        "Edit the [timeline](timeline.py) and its source files, as described in the "
        "[handoff](../PLAN.md), to change the actual cut.",
        "",
        "## Running order",
        "",
        "| Scene | Film | Story | Source |",
        "| --- | --- | --- | --- |",
    ]
    for i, r in enumerate(rows):
        a, b = r['sec'], r['end']
        lines.append(f"| [{i:02}](#scene-{i:02}) | {tc(a)[3:]}–{tc(b)[3:]} "
                     f"| {r['heading']} · {r['detail']} | {source(r['stream'])} |")
    for i, r in enumerate(rows):
        a, b = r['sec'], r['end']
        lines += ["", f"## Scene {i:02}", "",
                  f"**{tc(a)[3:]}–{tc(b)[3:]} · {r['heading']}** · {source(r['stream'])}", ""]
        if 60 <= a < 455 or 465 <= a < 510:
            names = [f"{when(a + offset)} {portraits[key]}" for offset, key in cards(r)]
            lines += ["Portrait schedule · " + " → ".join(names), ""]
            if r['focus']:
                lines += ["Scene focus · " + ", ".join(groups[k] for k in r['focus']), ""]
            lines += [f"Panel · {r['detail']} · {r['stat']}", ""]
        for start, end, player, action, cost, scene, stream in calls:
            if scene == a:
                lines += [f"**Decision** · {when(start)}–{when(end)} · {player} · {action} · "
                          f"{cost} · {source(stream)}", ""]
        for _, _, key in r['lines']:
            if key in live:
                start, end = slots[key]
                _, _, stream, _, label, result, reveal = live[key]
                lines += [f"**Tray** · {when(start)}–{when(end)} · {label} · {source(stream)} "
                          f"· {result} at {when(start + reveal)}", ""]
                if key == '@ones':
                    lines += [f"Second throw · 5+ at {when(start+4.71)} · "
                              f"outcome at {when(start+6.57)}", ""]
        lines += ["| In–out | Track | Caption |", "| --- | --- | --- |"]
        for begin, end, words in captions_at(r):
            key = next(k for x, y, k in r['lines'] if x <= begin < y)
            track = "Table" if key in live else "Vox" if key in comms else "Narrator"
            lines.append(f"| {when(a+begin)}–{when(a+end)} | {track} | {' '.join(words.split())} |")
    assert rows[-1]['end'] == duration
    return "\n".join(lines) + "\n"


def cues():
    # This is an editorial list. Runtime gain adjustments are applied by mixdown.py.
    for kind, beds in [('music', music), ('ambience', air)]:
        for start, end, name, offset, gain, up, down in beds:
            yield start, kind, name, end-start, offset, gain, 0, up, down, ''
    for start, name, gain, pan, span in events(calls):
        yield start, 'effect', name, span or '', 0, gain, pan, '', '', ''
    for key, (role, words, name, length) in comms.items():
        yield slots[key][0], 'vox', name, length, 0, '', '', '', '', key


def as_csv(header, entries):
    output = io.StringIO()
    writer = csv.writer(output, lineterminator='\n')
    writer.writerow(header)
    for entry in entries:
        writer.writerow(round(v, 6) if isinstance(v, float) else v for v in entry)
    return output.getvalue()


def library(base, names, pack):
    base = base.resolve()
    index = base / '_extracted_files.csv'
    if not index.is_file():
        raise SystemExit(f"Missing {index}. Set DOW4_SOUNDS to the extracted library directory.")
    files = {}
    with index.open(encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f):
            key = row['clip']
            if key not in names:
                continue
            item = (base / row['file'].replace('\\', '/')).resolve()
            if not item.is_relative_to(base) or item.suffix.lower() != '.wav' or key in files:
                raise SystemExit(f"Check the index entry for {key}")
            if not item.is_file() or item.stat().st_size != int(row['bytes']):
                raise SystemExit(f"Missing or wrong size: {item}")
            files[key] = item
    missing = names - files.keys()
    if missing:
        raise SystemExit("Missing from audio index: " + ', '.join(sorted(missing)))
    print(f"Matched {len(files)} recordings under {base}")
    if not pack:
        return
    # Keep only the used clips and the columns the mixer reads. No machine paths.
    paths = [(key, files[key].relative_to(base).as_posix(), files[key].stat().st_size)
             for key in sorted(files)]
    target = work / 'Cut05-private-audio.zip'
    with ZipFile(target, 'w', ZIP_DEFLATED, compresslevel=2) as z:
        z.writestr('_extracted_files.csv', as_csv(['clip', 'file', 'bytes'], paths))
        for key, relative, _ in paths:
            z.write(files[key], relative)
    with ZipFile(target) as z:
        if z.testzip() is not None or len(z.namelist()) != len(paths)+1:
            raise SystemExit("The audio transfer failed its archive check.")
    print(f"Private transfer only: {target}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Refresh the tracked plan and cue sheet')
    parser.add_argument('--check-audio', action='store_true', help='Check the private audio library')
    parser.add_argument('--pack-audio', action='store_true', help='Make a private ZIP under work/cut05')
    args = parser.parse_args()
    entries = sorted(cues())
    header = ['film_seconds', 'kind', 'clip', 'span_seconds', 'source_offset_seconds',
              'cue_db', 'pan', 'fade_in_seconds', 'fade_out_seconds', 'vox_id']
    for path, content in [(root/'PLAN.md', plan()), (root/'audio-cues.csv', as_csv(header, entries))]:
        if args.write:
            path.write_text(content, encoding='utf8', newline='\n')
        if path.read_text(encoding='utf8') != content:
            raise SystemExit(f"Out of date: {path}. Run python cut05/handoff.py --write")
    names = {r[2] for r in entries}
    print(f"{len(rows)} scenes, {len(entries)} audio cues, {len(names)} distinct game clips")
    if args.check_audio or args.pack_audio:
        library(Path(os.environ.get('DOW4_SOUNDS', r'G:\AI\dow4 sounds')), names, args.pack_audio)


if __name__ == '__main__':
    main()
