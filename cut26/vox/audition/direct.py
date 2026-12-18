"""Generate acted battlefield takes offline. No voice reference, game audio, or network input."""
import argparse
import hashlib
import os
import re
from takes import work, words, cast, np, wavfile

studio = work / 'combat'
studio.mkdir(exist_ok=True)
model = work / 'Qwen'
revision = '5ecdb67327fd37bb2e042aab12ff7391903235d3'

# The speaker is already in the fight. Direct the action, breath and stressed syllables.
directions = {
    'R006': ('Multiple enemies!',
             'A huge old male veteran in his sixties with a very deep, gravelly British bass. '
             'He suddenly sees a whole enemy squad behind his men. He bellows a warning at the top of '
             'his lungs over gunfire. Two fierce hammer blows, explosive attack on both words.'),
    'R007': ('We are death! Come among you!',
             'A massive male shock trooper in his forties with a low, brutally rough northern English '
             'baritone. Roar a furious battle cry as you charge. Hammer DEATH, catch half a breath, '
             'then spit the rest in one violent burst of defiance.'),
    'R012': ('On wings of fire!',
             'A male British knight captain in his thirties with a clear, ringing, heroic baritone. '
             'Shout a triumphant war cry to your brothers as you dive into combat. One breath, '
             'quick pickup, rising into a full throated yell on the last word.'),
    'R014': ('They shall be dust!',
             'A mature male English aristocrat with a low, rich, dark human voice. In battle he '
             'projects his voice across the ranks with icy contempt. An angry, commanding threat. '
             'A hard stress on SHALL, then bite down sharply on DUST.'),
    'R015': ('The abomination shall be brought low!',
             'A fanatical male warrior priest in his fifties with a deep, hoarse English voice. '
             'Shouting a furious curse at the monster in front of him, he rushes the first words '
             'and builds to a savage bellow of righteous fury on BROUGHT LOW. One breath.'),
    'R021': ('Objective locked!',
             'A young male motorcycle scout, a gritty mid-low London voice, a little out of breath. '
             'Yell a clipped, urgent confirmation over a roaring engine to your squad. Slap the '
             'stress on LOCKED and cut off hard.'),
}

extra = {
    'R001': ('R021','Roar the rallying cry to your riders as you launch into battle!'),
    'R002': ('R014','The legions are stirring. Announce their awakening with ominous authority.'),
    'R003': ('R014','A short, low marching order. Emphasize the last word.'),
    'R004': ('R021','Bark this order in a split second, accelerating into the fight.'),
    'R005': ('R006','An old warrior roaring a challenge over the thunder of his cannons.'),
    'R008': ('R006','A panicked warning at point blank range. Very quick and sharp.'),
    'R009': ('R015','A furious prayer in the middle of a sword fight. Attack the last word.'),
    'R010': ('R015','Bellow this short threat in a single breath.'),
    'R011': ('R021','Yell the order over roaring engines as you lead the charge.'),
    'R013': ('R007','One explosive syllable. Lead the charge with a deep roar!'),
    'R016': ('R014','Cold, dismissive and menacing, bite down on the last word.'),
    'R017': ('R021','Yell a brief, fierce war cry. Pronounce xenos as zee-noss.'),
    'R018': ('R015','Furiously bark this command as you strike a killing blow.'),
    'R019': ('R014','A very short, icy command for a volley.'),
    'R020': ('R007','A single sharp order over heavy gunfire. Quick, loud, explosive.'),
    'R022': ('R012','A victorious battle cry from a battered warrior. Two short triumphant bursts.'),
}
character = {
    'R006':'A huge old male veteran with a deep, gravelly British bass, bellowing over gunfire.',
    'R007':'A massive male shock trooper with a low, brutally rough northern English baritone.',
    'R012':'A male British knight with a clear, heroic baritone, shouting in triumph.',
    'R014':'British English, male in his sixties with a dark, velvety bass, crisp upper-class diction. Commanding, forcefully projected.',
    'R015':'A fanatical male warrior priest in his fifties with a deep, hoarse English voice.',
    'R021':'Young man with an East London accent, shouting to be heard, urgent and out of breath!',
}

def dialogue(key):
    # The release timeline supplies the A/B reference. Keep the approved rewrite separate.
    return 'No Mercy!' if key=='R020' else words(key)

def script(key, take):
    if key=='R020' and take==2:
        # Third option in Terminator-3-options.mp3, selected by John.
        return dialogue(key).upper(), ('British English, middle-aged man, very deep and hoarse. '
                'Roar this fast, defiant battle cry in a single breath! Very short, clipped and aggressive. '
                'Isolated voice.'), 29411
    if key in extra:
        role, action = extra[key]
        line = words(key).rstrip('!.')+'!'
        if take%2==0: line=line.upper()
        style = 'British male. Shouting at full volume in a gravelly voice. ' if take%2==0 else 'Deep, forceful male battle shout! '
        direction = style+character[role]+' '+action+' Close studio microphone. Isolated speech only.'
        if take in (2,3):
            line=words(key).rstrip('!.')+'!'
            if take==3: line=line.replace(',','').replace('Scythe','SCYTHE')
            direction='Male, older, very deep raspy bass. A loud and fierce short battle cry! '+action+' Fast and clear. Isolated studio voice.'
            if key=='R011': direction+=' The first word rhymes with writhe.'
        assert re.findall('[a-z]+', line.lower()) == re.findall('[a-z]+', words(key).lower())
        return line, direction, 27000+100*int(key[1:])+take
    line, direction = directions[key]
    if take % 3 == 1:
        line = line.upper()
        direction = 'Shout as loud as you can! ' + direction
    if take % 3 == 2:
        line = words(key).rstrip('!.') + '!'
        direction = ('Video game combat bark. Deep male voice, British accent. '
                     'A raw, loud, aggressive yell under fire! ' + direction)
    if take in (3,4):
        direction = {
            'R006':'Elderly man, extremely deep bass, thick Scottish accent, guttural gravelly growl. Bellow the warning, short and furious!',
            'R007':'British English, middle-aged man, deep and hoarse. Shout this battle cry fiercely in one quick, continuous breath!',
            'R012':'British English, male, sonorous, resonant baritone. A glorious, ringing battle cry. Shout with conviction!',
            'R014':'British English, male in his sixties with a dark, velvety bass and crisp upper-class diction. A cold, contemptuous command, forcefully projected. Strike the last word.',
            'R015':'Older Englishman with a huge raspy bass voice. Yell a furious battle cry, fast and breathless, building to a roar at the end!',
            'R021':'Young man with an East London accent, shouting to be heard, short, urgent and out of breath!',
        }[key]
        line = words(key).rstrip('!.')+'!'
        if take == 4:
            line = line.upper()
            direction = 'British male. Shouting at full volume in a gravelly voice. '+direction
    direction += ' Close studio microphone. Isolated speech only.'
    assert re.findall('[a-z]+', line.lower()) == re.findall('[a-z]+', words(key).lower())
    seed = 26000 + 100 * int(key[1:]) + take
    return line, direction, seed

def recording(key, take):
    data = repr((revision, *script(key, take))).encode()
    return studio / f'{key}-take{take}-{hashlib.sha256(data).hexdigest()[:10]}.wav'

def render(performances):
    os.environ.update(HF_HUB_OFFLINE='1', HF_HUB_DISABLE_TELEMETRY='1',
                      TRANSFORMERS_OFFLINE='1', TOKENIZERS_PARALLELISM='false')
    import torch
    from qwen_tts import Qwen3TTSModel
    voice = Qwen3TTSModel.from_pretrained(str(model), device_map='cuda:0',
            dtype=torch.bfloat16, attn_implementation='sdpa', local_files_only=True)
    for key, take in performances:
        dest = recording(key, take)
        line, direction, seed = script(key, take)
        if not dest.exists():
            torch.manual_seed(seed)
            batch, rate = voice.generate_voice_design(text=line, language='English',
                    instruct=direction, max_new_tokens=35 if key=='R020' and take==2 else 72, temperature=.93)
            assert rate == 24000 and np.isfinite(batch[0]).all()
            wavfile.write(dest, rate, batch[0].astype('f'))
        rate, x = wavfile.read(dest)
        print(key, take, round(len(x)/rate, 3), dest.name, flush=True)
        group=extra if key in extra else directions
        if all(recording(k,take).exists() for k in group):
            listen(take,group)

def listen(take, keys):
    clips = []
    for key in keys:
        rate, x = wavfile.read(recording(key, take))
        clips.extend((.84*x/max(np.max(abs(x)),.001), np.zeros(round(.37*rate),'f')))
    name='additional' if keys is extra else 'options'
    wavfile.write(studio / f'{name}-{take}.wav', rate, np.concatenate(clips))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--takes', type=int, nargs='+', default=[0,1,2])
    parser.add_argument('--keys', choices=[*directions,*extra], nargs='+')
    parser.add_argument('--rest', action='store_true')
    parser.add_argument('--selected', action='store_true')
    args = parser.parse_args()
    args.keys=args.keys or (list(extra) if args.rest else [c['id'] for c in cast])
    if args.selected:
        if args.rest:
            from allcalls import selected
        else:
            from combat import selected
        render([(key,selected[key]) for key in args.keys])
    else:
        render([(key,k) for k in args.takes for key in args.keys])
