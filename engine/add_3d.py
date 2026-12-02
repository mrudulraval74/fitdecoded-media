"""Overlay real 3D objects (Three.js, engine/make_3d.mjs) onto a rendered FitDecoded Reel.

Usage: python3 add_3d.py IN.mp4 3d.json OUT.mp4
3d.json: {"items": [{"obj": "roti", "t": 0.2, "dur": 2.8, "x": 560, "y": 170, "size": 460, "motion": "fly"}, ...]}
  obj/motion/text/color as in make_3d.mjs; x, y = top-left corner in the 1080x1920 frame; t = start (s).
  Place items on empty photo areas (usually the top half under the logo, y 150-700), never over
  headlines, HUD stat cards, list rows, subtitles or the CTA buttons. 1-3 items per Reel is plenty.
Run order: render -> add_3d.py -> voiceover.py mix. Setup once: sh engine/setup3d.sh.
"""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def main(inp, spec_path, out):
    items = json.load(open(spec_path))["items"]
    tmp = tempfile.mkdtemp()
    args = ["ffmpeg", "-y", "-loglevel", "error", "-i", inp]
    fc, last = [], "0:v"
    for i, it in enumerate(items):
        d = os.path.join(tmp, f"o{i}")
        cfg = {k: it[k] for k in ("obj", "dur", "size", "motion", "text", "color") if k in it}
        cfg.setdefault("size", 460); cfg.setdefault("dur", 3.0)
        json.dump(cfg, open(d + ".json", "w"))
        subprocess.run(["node", os.path.join(HERE, "make_3d.mjs"), d + ".json", d], check=True)
        t, dur = float(it.get("t", 0)), float(cfg["dur"])
        args += ["-framerate", "30", "-i", os.path.join(d, "f_%04d.png")]
        fo = max(0.0, dur - 0.25)
        fc.append(f"[{i + 1}:v]format=rgba,fade=t=out:st={fo:.2f}:d=0.25:alpha=1,setpts=PTS+{t:.2f}/TB,split[q{i}][r{i}]")
        # soft dark shadow under the object so it reads on busy photos
        fc.append(f"[r{i}]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.55,boxblur=18:2[s{i}]")
        fc.append(f"[{last}][s{i}]overlay=x={int(it['x']) + 14}:y={int(it['y']) + 26}:eof_action=pass:"
                  f"enable='between(t,{t:.2f},{t + dur:.2f})'[w{i}]")
        last = f"w{i}"
        fc.append(f"[{last}][q{i}]overlay=x={int(it['x'])}:y={int(it['y'])}:eof_action=pass:"
                  f"enable='between(t,{t:.2f},{t + dur:.2f})'[v{i}]")
        last = f"v{i}"
    args += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-map", "0:a?",
             "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
             "-c:a", "copy", "-movflags", "+faststart", out]
    subprocess.run(args, check=True)
    print(f"3d: {len(items)} objects -> {out}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
