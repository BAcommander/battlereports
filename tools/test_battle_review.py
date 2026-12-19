"""Offline regression checks for the new-game skill. Run with Python and Node."""
from pathlib import Path
import json
import subprocess
import shutil
import sys
import tempfile
import unittest
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/ba-battle-report/scripts"))
import review
import check_media
import intake


class ReviewTests(unittest.TestCase):
    def setUp(self):
        key = "OsyarzuMzEA"
        self.game = dict(
            id=key, url="https://youtu.be/" + key, source_duration=12000,
            players=["John", "Andrew"], units=[], events=[], final=[58, 71],
            scores=[
                dict(source_s=9600, film_s=0, reason="Prior score", delta=[58, 61], total=[58, 61]),
                dict(source_s=10520, film_s=2, reason="Two cards", delta=[0, 5], total=[58, 66]),
                dict(source_s=10520, film_s=4, reason="Forward Position", delta=[0, 5], total=[58, 71]),
            ],
            score_checks=[dict(source_s=10520, reason="Forward Position", total=[58, 71])],
        )
        self.edit = dict(
            id=key, cut="cut01", title="Test", notice="Approximate routes", duration=6,
            scenes=[dict(sec=0, heading="Board", stream=9600)],
            sources=[dict(sec=1, end=2, heading="Tray", stream=9999),
                     dict(sec=2.75, end=3, heading="Question", stream=5847.8),
                     dict(sec=3.125, end=3.875, heading="Reply", stream=5853.48)],
            lines=[[0, 1, "Test"]],
        )

    def test_offline_intake_preserves_game(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            key = "Example1234"
            prefix = root / "recording"
            metadata = dict(id=key, duration=120, title="Second match",
                            description="Army list https://example.org/list",
                            chapters=[dict(start_time=12, title="Deployment")])
            prefix.with_suffix(".info.json").write_text(json.dumps(metadata), encoding="utf8")
            caps = dict(events=[dict(tStartMs=12345, segs=[dict(utf8="Turn one")])])
            prefix.with_suffix(".en.json3").write_text(json.dumps(caps), encoding="utf8")
            cmd = [sys.executable, intake.__file__, "https://youtu.be/" + key,
                   "--offline", "--cached-prefix", str(prefix), "--root", tmp]
            subprocess.run(cmd, check=True, capture_output=True)
            evidence = root / "work" / "reports" / key
            index = intake.read(evidence / "index.json")
            self.assertEqual(index["possible_lists"], [metadata["description"]])
            self.assertEqual(index["chapters"], [dict(source_s=12, title="Deployment")])
            self.assertEqual((evidence / "transcript.tsv").read_text("utf8"), "12.345\tTurn one\n")
            path = root / "reports" / key / "game.json"
            game = intake.read(path)
            self.assertEqual(game["units"], [])
            game["players"] = ["Red", "Green"]
            intake.write(path, game)
            subprocess.run(cmd, check=True, capture_output=True)
            self.assertEqual(intake.read(path), game)
            mismatch = subprocess.run([*cmd[:2], self.game["url"], *cmd[3:]], capture_output=True)
            self.assertNotEqual(mismatch.returncode, 0)
            self.assertIn(b"Video ID mismatch", mismatch.stderr)
            self.assertFalse((root / "reports" / self.game["id"]).exists())

    @unittest.skipUnless(shutil.which("ffmpeg"), "Requires FFmpeg on PATH")
    def test_media_delivery(self):
        with tempfile.TemporaryDirectory() as tmp:
            clip = Path(tmp) / "sample.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            "color=black:s=64x36:r=24:d=1", "-f", "lavfi", "-i",
                            "sine=frequency=440:sample_rate=48000:duration=1",
                            "-c:v", "libx264", "-c:a", "aac", str(clip)], check=True)
            check_media.check(clip, 24, 1)
            metadata = Path(tmp) / "chapters.txt"
            metadata.write_text(";FFMETADATA1\n[CHAPTER]\nTIMEBASE=1/1000\nSTART=0\nEND=750\ntitle=Setup\n"
                                "[CHAPTER]\nTIMEBASE=1/1000\nSTART=750\nEND=1000\ntitle=Award\n")
            marked = Path(tmp) / "marked.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-i", str(clip), "-i", str(metadata),
                            "-map_chapters", "1", "-c", "copy", str(marked)], check=True)
            chapters = [[0, "Setup"], [.75, "Award"]]
            check_media.check(marked, 24, chapters=chapters)
            with self.assertRaisesRegex(ValueError, "expected 2 chapters"):
                check_media.check(clip, 24, chapters=chapters)
            with self.assertRaisesRegex(ValueError, "chapter 1"):
                check_media.check(marked, 24, chapters=[[0, "Setup"], [.5, "Award"]])
            with self.assertRaisesRegex(ValueError, "decoded 24 frames"):
                check_media.check(clip, 48)
            with self.assertRaisesRegex(ValueError, "expected 2 audio tracks"):
                check_media.check(clip, 24, 2)
            with self.assertRaisesRegex(ValueError, "audio 0 lasts"):
                check_media.check(clip, 48, 1, audio_only=True)

    def test_swapped_awards(self):
        review.verify(self.game, self.edit)
        a, b = self.game["scores"][1:]
        a["reason"], b["reason"] = b["reason"], a["reason"]
        with self.assertRaisesRegex(ValueError, "Forward Position"):
            review.verify(self.game, self.edit)

    def test_inserts(self):
        for start, end, stream in [(3.75, 4, 1), (4, 4, 1), (4, 7, 1), (4, 5, 12000)]:
            with self.subTest(start=start, end=end, stream=stream), self.assertRaises(ValueError):
                second = dict(sec=start, end=end, stream=stream, heading="Next")
                review.verify(self.game, {**self.edit, "sources": self.edit["sources"] + [second]})

    def test_portable_player(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "review"
            out.mkdir()
            for media in ("Master.mp4", "Review-720p.mp4", "Highlights.mp4"):
                (out / media).write_bytes(b"fixture")
            review.build(self.game, self.edit, out, True)
            with ZipFile(next(out.parent.glob("*.zip"))) as bundle:
                page = bundle.read("Review.html").decode()
                self.assertNotIn("Master.mp4", page)
                self.assertIn("Highlights.mp4", bundle.namelist())
                self.assertIn('href="Highlights.mp4"', page)
                data = bundle.read("review-data.js").decode()
            controller = page.split("<script>")[1].split("</script>")[0]
            mock = """
const assert = require("node:assert/strict"), ui = {}
function element(){
 return {currentTime:0,children:[],previousElementSibling:{},classList:{toggle(){}},
   querySelectorAll(){return [{}]},add(){},append(){},setAttribute(){},pause(){},
   addEventListener(){},replaceChildren(){},focus(){},setSelectionRange(){}}
}
const document={createElement:element,getElementById:id=>ui[id]??=element()}
function Option(){}
"""
            check = """
for(const [t,name,source] of [[.99,'Board',9600],[1,'Tray',9999],[2,'Board',9600],
    [2.75,'Question',5847],[3,'Board',9600],[3.125,'Reply',5853],[3.875,'Board',9600]]){
 ui.player.currentTime=t
 ui.player.onseeked()
 assert.equal(ui.scene.textContent,name)
 assert.ok(ui.source.href.endsWith('&t='+source+'s'))
 ui.notes.value=''
 ui.note.onclick()
 assert.ok(ui.notes.value.includes(name+'  [source '+time(source)+']'))
}
"""
            subprocess.run(["node", "-"], input=mock + data + controller + check,
                           encoding="utf8", check=True)


if __name__ == "__main__":
    unittest.main()
