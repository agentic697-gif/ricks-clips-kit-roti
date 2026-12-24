"""Add Indonesian chef VO (vo/seg1..9.mp3, timed in vo/script.json) over the
existing final.mp4. Visual stream copied untouched; existing music/SFX ducked
under the VO with sidechain compression. No scene re-render."""
import json, os, subprocess, sys

SRC, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "vo", "script.json")))
segs = d["segments"]
DUR = 100.0

inputs = ["-i", SRC]
for s in segs:
    inputs += ["-i", os.path.join(HERE, "vo", f"seg{s['stage']}.mp3")]

fc = []
for i, s in enumerate(segs, start=1):
    ms = int(s["start"] * 1000)
    fc.append(f"[{i}:a]aresample=44100,adelay={ms}:all=1,apad=whole_dur={DUR}[v{i}]")
fc.append("".join(f"[v{i}]" for i in range(1, len(segs) + 1))
          + f"amix=inputs={len(segs)}:duration=first:normalize=0,"
            "acompressor=threshold=-18dB:ratio=3:attack=10:release=200,volume=1.5,asplit=2[vo][vosc]")
fc.append("[0:a]aresample=44100,volume=0.9[bed]")
fc.append("[bed][vosc]sidechaincompress=threshold=0.015:ratio=10:attack=15:release=450:makeup=1[duck]")
fc.append(f"[duck][vo]amix=inputs=2:duration=first:normalize=0,"
          f"loudnorm=I=-14:TP=-1.2:LRA=11,atrim=0:{DUR}[a]")

subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs,
                "-filter_complex", ";".join(fc),
                "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-t", f"{DUR:.3f}",
                "-movflags", "+faststart", OUT], check=True)
print("done", OUT, len(segs), "VO segments")
