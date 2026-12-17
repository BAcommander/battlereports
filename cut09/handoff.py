from timeline import (calls, captions_at, cards, comms, duration, groups, live,
                      portraits, root, rows, slots, tc, work)



def when(seconds):
    ms = round(seconds * 1000)
    return f"{ms // 60000:02}:{ms // 1000 % 60:02}.{ms % 1000:03}"


def source(seconds):
    return f"[{tc(seconds)}](https://www.youtube.com/watch?v=OsyarzuMzEA&t={int(seconds)}s)"


def plan():
    lines = [
        f"# Cut {root.name[-2:]} · complete edit plan",
        "",
        "[Edit notes](README.md) · [Player](review/Review.html) · "
        "[Original backing cues](../cut05/audio-cues.csv) · [Rebuild](README.md#rebuild-on-windows)",
        "",
        "This is the delivered edit. It contains spoilers. Scene numbers are the zero-based "
        "render indices. Times use film minutes, seconds and milliseconds. Source links seek "
        "the original broadcast near each passage. The unit voices are dramatised. "
        "Only the entries labelled **Table** use the players’ microphones.",
        "",
        "Set BA_PASS to the cut number and run `python cut09/handoff.py` after changing the timeline. "
        "Edit the [timeline](../cut09/timeline.py) and its source files, as described in the "
        "[handoff](README.md), to change the actual cut.",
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
        if 60 <= a < 455 or 471 <= a < 516:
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
                    lines += [f"Second throw · 5+ Feel No Pain at {when(start+4.71)} · "
                              f"outcome at {when(start+6.57)}", ""]
        lines += ["| In–out | Track | Caption |", "| --- | --- | --- |"]
        for begin, end, words in captions_at(r):
            key = next(k for x, y, k in r['lines'] if x <= begin < y)
            track = "Table" if key in live else "Vox" if key in comms else "Narrator"
            lines.append(f"| {when(a+begin)}–{when(a+end)} | {track} | {' '.join(words.split())} |")
    assert rows[-1]['end'] == duration
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    (root / "PLAN.md").write_text(plan(),encoding="utf8")
