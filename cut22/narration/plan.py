"""Offline Cut 22 text review and incremental Sawyer take planner. No TTS client."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
WORK = ROOT / 'work' / 'sawyer'
PROFILE = dict(voice_id='8dEUmyPMdDdK91vboYih', model_id='eleven_v4',
               language_code='en', output_format='mp3_44100_192')
FORMAT = 'BA-Cut22-narration-1'
OPENING_HASH = 'ce88d12673c7ac2259c6efee48a965b864b9d80e456af9b522c12cab6930a98f'
SPLITS = [0, 2.50, 5.12, 7.42, 11.20]
DRAFT = {'N001': 'Even the sons of Sanguinius…', 'N002': 'must one day face Death.'}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def key(data):
    return digest(json.dumps(data, ensure_ascii=False, sort_keys=True).encode())


def take_id(text, profile=None):
    # Keep film time, cue number, mix, surrounding lines and notes out of the key.
    return key(dict(profile=PROFILE if profile is None else profile, text=text))


def script():
    raw = (HERE.parent / 'review/review-data.js').read_text(encoding='utf-8')
    edit = json.loads(raw.strip().removeprefix('const edit = ').removesuffix(';'))
    groups = json.loads((HERE.parent / 'protected-lines.json').read_text(encoding='utf-8'))
    protected = {line for group in groups.values() for line in group}
    rows, counts = [], Counter()
    for start, end, text in edit['lines']:
        number, scene = next((i, s) for i, s in enumerate(edit['scenes'], 1)
                             if s['sec'] <= start < s['end'])
        if text.startswith(('[TABLE]', '[JOHN]', '[ANDREW]')):
            kind = 'Table'
        elif text.startswith('['):
            kind = 'Radio'
        else:
            kind = 'Narration'
        counts[kind] += 1
        rows.append(dict(id=kind[0]+str(counts[kind]).zfill(3), kind=kind,
                         scene=number, title=scene['heading'], start=start, end=end,
                         original=text, protected=text in protected))
    if counts != Counter(Narration=144, Radio=22, Table=27) or protected - {r['original'] for r in rows}:
        raise ValueError('Cut 22 dialogue changed. Reconcile the source and protected wording first.')
    return dict(format=FORMAT, revision=key(rows), draft=DRAFT.copy(), rows=rows)


def load_edits(source, document):
    if document is None:
        return source['draft'].copy()
    if any(document.get(k) != source[k] for k in ('format', 'revision')):
        raise ValueError('Export is from a different script revision.')
    saved = document['rows']
    if [r['id'] for r in saved] != [r['id'] for r in source['rows']]:
        raise ValueError('Missing, duplicated or reordered cues.')
    edits = {}
    for row, proposed in zip(source['rows'], saved):
        text = proposed['text']
        if not isinstance(text, str) or not text.strip() or proposed['original'] != row['original']:
            raise ValueError('Check the original and proposed text in ' + row['id'])
        if row['kind'] != 'Narration' and text != row['original']:
            raise ValueError('Live or radio audio cannot become a narration request.')
        edits[row['id']] = text
    # An export from a tab opened before the choice may still have the old intro.
    # Preserve explicit changes and intentional undo in the current editor.
    if 'draft' not in document and all(edits[r['id']] == r['original']
                                       for r in source['rows'] if r['id'] in source['draft']):
        edits.update(source['draft'])
    return edits


def opening():
    # One take already paid for. Each cue can independently reuse its own region.
    recipe = HERE / 'opening.json'
    take = json.loads(recipe.read_text(encoding='utf-8'))
    candidates = [HERE / 'audition/Sawyer.mp3', ROOT / 'work/voice-test/opening/Sawyer.mp3']
    audio = next((p for p in candidates if p.is_file() and digest(p.read_bytes()) == OPENING_HASH), None)
    # A source missing from a fresh checkout should never turn into a new charge.
    return {take_id(text, take['profile']): dict(audio=audio.relative_to(ROOT).as_posix() if audio else None,
            start=SPLITS[n], end=SPLITS[n+1]) for n, text in enumerate(take['lines'])}


def cached(key_id, cache):
    file = cache / (key_id + '.mp3')
    metadata = cache / (key_id + '.json')
    if not file.exists() and not metadata.exists():
        return None
    if file.is_file() and metadata.is_file():
        info = json.loads(metadata.read_text(encoding='utf-8'))
        if (file.stat().st_size > 0 and info.get('sha256') == digest(file.read_bytes())
                and take_id(info['text'], info['profile']) == key_id):
            return dict(audio=file.name)
    raise ValueError('Partial or damaged take. Recover locally before considering a retry. ' + key_id)


def save_take(text, audio, cache=WORK / 'takes'):
    """Archive a verified dry response without overwriting a prior take."""
    if not audio:
        raise ValueError('Empty recording')
    fingerprint = take_id(text)
    cache.mkdir(parents=True, exist_ok=True)
    if cached(fingerprint, cache):
        raise FileExistsError('A take is already saved for this wording.')
    with (cache / (fingerprint + '.mp3')).open('xb') as f:
        f.write(audio)
    with (cache / (fingerprint + '.json')).open('x', encoding='utf-8') as f:
        json.dump(dict(profile=PROFILE, text=text, sha256=digest(audio)), f, ensure_ascii=False)
    return fingerprint


def plan(source, document=None, cache=WORK / 'takes'):
    edits = load_edits(source, document)
    known, reuse, batches, planned = opening(), [], [], {}
    for row in source['rows']:
        if row['kind'] != 'Narration':
            continue
        text = edits.get(row['id'], row['original'])
        fingerprint = take_id(text)
        cue = dict(id=row['id'], text=text, key=fingerprint, start=row['start'], end=row['end'])
        found = known.get(fingerprint) or cached(fingerprint, cache)
        if found:
            reuse.append(dict(cue, **found))
        elif fingerprint in planned:
            reuse.append(dict(cue, fromCue=planned[fingerprint]))
        else:
            if not batches or batches[-1]['scene'] != row['scene'] or len(batches[-1]['takes']) == 4:
                batches.append(dict(scene=row['scene'], title=row['title'], takes=[]))
            batches[-1]['takes'].append(cue)
            planned[fingerprint] = row['id']
    changes = [r['id'] for r in source['rows'] if edits.get(r['id'], r['original']) != r['original']]
    # Keep editorial notes with the plan. They never enter a TTS payload.
    notes = {r['id']: r['note'] for r in document['rows'] if r.get('note')} if document else {}
    return dict(status='review only', profile=PROFILE, revision=source['revision'], notes=notes,
                changed=changes, reused=reuse, batches=batches, requests=len(planned),
                characters=sum(len(c['text']) for b in batches for c in b['takes']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('review', nargs='?', type=Path, help='JSON downloaded from the offline editor')
    parser.add_argument('--output', type=Path, help='Optional new local plan JSON file')
    args = parser.parse_args()
    doc = json.loads(args.review.read_text(encoding='utf-8-sig')) if args.review else None
    result = plan(script(), doc)
    if any('audio' in row and row['audio'] is None for row in result['reused']):
        print('Restore the existing Sawyer opening MP3 from the local archive before mixing. No replacement scheduled.')
    print('Offline only. Reuse %d. Pending %d takes across %d batches, %d characters.' %
          (len(result['reused']), result['requests'], len(result['batches']), result['characters']))
    if result['changed']:
        print('Changed wording', ', '.join(result['changed']))
    if args.output:
        with args.output.open('x', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)


if __name__ == '__main__':
    main()
