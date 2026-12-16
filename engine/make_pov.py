"""FitDecoded POV / meme Reel (1080x1920, 30 fps, ~8-10 s): relatable "POV:" moment -> reaction -> the fix.

Usage: python3 make_pov.py spec.json out.mp4 cover.jpg
Writes out.vo.json too (Hindi voice lines from each scene's "vo"), ready for voiceover.py mix.

Spec:
{
 "aud": "IT/desk",
 "scenes": [
  {"type": "pov", "dur": 3.2, "photo": "FitDecoded_40.jpg", "focus": [0.5, 0.4],
   "text": "POV: 9 hours on a laptop and you stand up like you're *70*", "emoji": "1f62d", "vo": "..."},
  {"type": "pov", "dur": 2.6, "photo": "FitDecoded_36.jpg", "style": "lime",
   "text": "Your back after one sprint review", "emoji": "1f480", "vo": "..."},
  {"type": "fix", "dur": 3.6, "photo": "FitDecoded_24.jpg", "title": "THE FIX",
   "items": ["Stand up every ~45 min", "Walk on every call", "Stretch chest + hips"],
   "send": "Send this to your office buddy", "vo": "..."}
 ]
}
pov  : meme caption box at the top (style "white" = classic white meme bar, "lime" = lime brush caption),
       big Fluent 3D emoji reaction that pops in and wobbles. *word* = highlighted word.
fix  : THE FIX label + 2-3 check rows + a send-to-a-friend pill (the share prompt).
emoji: a Fluent 3D icon code in engine/icons/<code>.webp (e.g. 1f62d sob, 1f480 skull, 1f602 joy, 1f926 facepalm).
"""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw
import fd2 as F
from render_reel import make_audio
from render_reel2 import bg, ease, pop, anim_paste, layer, static_layer

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
_emo = {}


def star_words(text):
    """'*2 minute* chalo' -> '*2* *minute* chalo' so a highlight that wraps onto the next line stays right."""
    import re
    return re.sub(r"\*([^*]+)\*", lambda m: " ".join(f"*{w}*" for w in m.group(1).split()), text)


def emoji(code, size):
    k = (code, size)
    if k not in _emo:
        im = Image.open(os.path.join(HERE, "icons", f"{code}.webp")).convert("RGBA")
        _emo[k] = im.resize((size, size), Image.LANCZOS)
    return _emo[k]


def meme_bar(L, text, y=250):
    """Classic white meme caption: black bold text on a white rounded box; *word* in a lime pill."""
    d = ImageDraw.Draw(L)
    f = F.font("black_i", 66)
    words = star_words(text).split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test.replace("*", ""), font=f) > W - 200 and cur:
            lines.append(cur); cur = w
        else:
            cur = test
    lines.append(cur)
    lh = 84
    h = len(lines) * lh + 60
    d.rounded_rectangle([60, y, W - 60, y + h], radius=34, fill=(255, 255, 255))
    yy = y + 30
    for ln in lines:
        x = (W - d.textlength(ln.replace("*", ""), font=f)) / 2
        for i, part in enumerate(ln.split("*")):
            if not part:
                continue
            pw = d.textlength(part, font=f)
            if i % 2 == 1:
                d.rounded_rectangle([x - 8, yy + 2, x + pw + 8, yy + lh - 6], radius=12, fill=F.LIME)
            d.text((x, yy), part, font=f, fill=F.INK)
            x += pw
        yy += lh
    return y + h


def frame(s, si, t, gt, total):
    img = bg(s, t, s["dur"], dark=0.45 if s["type"] == "fix" else 0.15)
    F.logo(img, 60, 70, 0.7, tagline=False)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, int(W * gt / total), 10], fill=F.LIME)

    if s["type"] == "pov":
        if s.get("style") == "lime":
            Lc = static_layer((si, 1), lambda L: F.rich_text(L, s["text"].upper(), 0, 300, F.font("black_i", 92), W - 140, center=True, gap=1.05))
        else:
            Lc = static_layer((si, 1), lambda L: meme_bar(L, s["text"]))
        anim_paste(img, Lc, -0.4, t, dx=0)          # readable from the first frame
        k = pop((t - 0.35) / 0.45)
        if k > 0.03 and s.get("emoji"):
            size = int(380 * max(0.05, k))
            wob = math.sin(t * 7) * 6 * min(1, (t - 0.35) * 2)
            e = emoji(s["emoji"], 380).rotate(wob, resample=Image.BICUBIC, expand=False).resize((size, size), Image.BILINEAR)
            img.paste(e, ((W - size) // 2, 1080 - size // 2 + int(math.sin(t * 3.2) * 12)), e)

    else:  # fix
        L1 = static_layer((si, 1), lambda L: F.brush_label(L, s.get("title", "THE FIX"), 70, 330, size=96, seed=9))
        anim_paste(img, L1, 0, t)
        items = s["items"][:3]
        for i, it in enumerate(items):
            Li = static_layer((si, 10 + i), lambda L, it=it, i=i: F.item_rows(L, [["check", it, ""]], 80, 560 + i * 200, W - 160, title_size=58, desc_size=1, r=64))
            anim_paste(img, Li, 0.3 + i * 0.4, t)
        if s.get("send"):
            a = ease((t - 0.3 - len(items) * 0.4) / 0.3)
            if a > 0:
                Ls = static_layer((si, 2), lambda L: _send_pill(L, s["send"]))
                anim_paste(img, Ls, 0.3 + len(items) * 0.4, t, dx=0)
    return img


def _send_pill(L, text):
    d = ImageDraw.Draw(L)
    f = F.font("xbold", 44)
    tw = d.textlength(text, font=f)
    x0 = (W - tw - 130) / 2
    d.rounded_rectangle([x0, 1180, x0 + tw + 130, 1290], radius=55, fill=F.LIME)
    F.fa_icon(L, "paper-plane", int(x0 + 60), 1235, 46, color=F.INK)
    d.text((x0 + 100, 1205), text, font=f, fill=F.INK)


def main():
    spec = json.load(open(sys.argv[1]))
    out, cover = sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None
    sc = spec["scenes"]
    total = sum(s["dur"] for s in sc)
    cuts, acc, vo = [], 0.0, []
    for s in sc:
        cuts.append(acc)
        if s.get("vo"):
            vo.append({"t": round(acc + 0.1, 2), "text": s["vo"]})
        acc += s["dur"]
    if vo:
        vo[-1]["sub_y"] = 1420
        json.dump({"voice": spec.get("voice", "omega"), "speed": 1.05, "subs": True, "sub_y": 1500, "music_vol": 0.2,
                   "lines": vo}, open(out + ".vo.json", "w"), ensure_ascii=False, indent=1)
    wav = out + ".wav"
    make_audio(wav, total, cuts)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", wav, "-shortest", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    gt = 0.0
    for si, s in enumerate(sc):
        for i in range(int(round(s["dur"] * FPS))):
            p.stdin.write(frame(s, si, i / FPS, gt + i / FPS, total).convert("RGB").tobytes())
        gt += s["dur"]
    p.stdin.close(); p.wait(); os.remove(wav)
    if cover:
        frame(sc[0], 0, sc[0]["dur"] - 0.1, 0.01, total).convert("RGB").save(cover, "JPEG", quality=92)
    print("ok", out, f"{total:.1f}s")


if __name__ == "__main__":
    main()
