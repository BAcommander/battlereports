"""Render only the six local Kokoro performances. Read the spoken words from the final film."""
import json
import re
import sys
from pathlib import Path
import hashlib
import numpy as np
from scipy.io import wavfile

here = Path(__file__).resolve().parent
root = here.parents[2]
work = root/'work'/'vox6'
work.mkdir(exist_ok=True, parents=True)
film = root/'cut26'
cast = json.loads((film/'vox/cast.json').read_text(encoding='utf8'))
events = json.loads((film/'full-timeline.json').read_text(encoding='utf8'))
slots = {row['id']: row for row in events}
# Punctuation directs the read. The lexical content must always match the existing call.
readings = {
    'R006': [('Multiple enemies!',.98), ('Multiple... enemies!',1.03), ('Multiple ENEMIES!',1.04)],
    'R007': [('We are death, come among you.',1.00), ('We are Death. Come among you!',1.055), ('We ARE death... come among you.',1.02)],
    'R012': [('On wings of fire!',1.01), ('On wings of FIRE!',1.06), ('On wings... of fire!',1.06)],
    'R014': [('They shall be dust.',.92), ('They shall be... dust.',1.015), ('They SHALL be dust!',1.0)],
    'R015': [('The abomination shall be brought low!',1.015), ('The abomination... shall be brought low!',1.105), ('The abomination shall be brought low.',1.03)],
    'R021': [('Objective locked.',1.055), ('Objective... locked!',1.12), ('Objective locked!',1.005)],
}
chosen = {'R006':2,'R007':0,'R012':0,'R014':2,'R015':0,'R021':2}


def words(key):
    return slots[key]['text'].split(']',1)[1].strip()


def take_path(artist, index):
    key = artist['id']
    text, speed = readings[key][index]
    tokens = lambda s: re.findall('[a-z]+', s.lower())
    assert tokens(words(key)) == tokens(text), (key, text)
    digest = hashlib.sha256(f"{artist['local']}|{text}|{speed}".encode()).hexdigest()[:10]
    return work/f'{key}-{index}-{digest}.wav'


def render():
    from kokoro_onnx import Kokoro
    synth = Kokoro(str(root/'work/kokoro.onnx'),str(root/'work/voices.bin'))
    for artist in cast:
        for index in (range(3) if '--all' in sys.argv else [chosen[artist['id']]]):
            name = artist['local']
            key = artist['id']
            dest = take_path(artist,index)
            if not dest.exists():
                text, speed = readings[key][index]
                data, rate = synth.create(text,voice=name,lang='en-gb' if name.startswith('b') else 'en-us',
                                         speed=speed,sentence_pause=.13,clause_pause=.07)
                nz = np.flatnonzero(abs(data)>.002)
                data = data[max(0,nz[0]-450):nz[-1]+1200]
                wavfile.write(dest,rate,data.astype('f'))
            rate,data = wavfile.read(dest)
            print(key,index,name,round(len(data)/rate,3),flush=True)
    if '--all' in sys.argv:
        for artist in cast:
            clips = []
            for i in range(3):
                sr,a = wavfile.read(take_path(artist,i))
                clips.extend((a * (.7/np.max(abs(a))),np.zeros(int(sr*.39),'f')))
            wavfile.write(work/(artist['id']+'-options.wav'),sr,np.concatenate(clips))


if __name__ == '__main__':
    render()
