"""FitDecoded character skit Reel (1080x1920, 30 fps, ~12-16 s): two recurring characters talk in
speech bubbles (each voiced by a different Hindi voice), then a LESSON card with the CTA question.

Usage: python3 make_skit.py spec.json out.mp4 cover.jpg
Writes out.vo.json (per-line voices, no burned subtitles: the bubbles are the subtitles) for voiceover.py mix.

Spec:
{
 "title": "OFFICE vs GYM", "ep": "EP 1", "photo": "FitDecoded_22.jpg",
 "cast": {"A": {"name": "SHARMA UNCLE", "emoji": "1f474", "voice": "pratham"},
          "B": {"name": "CODER KUNAL", "emoji": "1f9d1-200d-1f4bb", "voice": "rohan"}},
 "lines": [{"who": "B", "dur": 2.8, "text": "Uncle, I go to the gym. *Fit* hoon na?", "vo": "...", "face": "1f60e"}, ...],
 "lesson": {"dur": 3.4, "text": "Gym is great. But *move every hour* too.", "tag": "SIT or WALK?", "vo": "..."}
}
- text: on-screen bubble (simple English/Hinglish, ≤ ~12 words, *word* = lime highlight). vo: the same line in Devanagari.
- face: optional emoji code that replaces the speaker's face for that line (e.g. 1f926 facepalm, 1f62d sob).
- Cast lives in posts/skits.md so the same characters come back every episode.
"""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
import fd2 as F
from render_reel import make_audio
from render_reel2 import ease, pop, anim_paste, layer
from make_pov import emoji

W, H, FPS = 1080, 1920, 30
POS = {"A": 270, "B": 810}
CY, SIZE = 1230, 380
_cache = {}


def star_words(text):
    """'*2 minute* chalo' -> '*2* *minute* chalo' so a highlight that wraps onto the next line stays right."""
    import re
    return re.sub(r"\*([^*]+)\*", lambda m: " ".join(f"*{w}*" for w in m.group(1).split()), text)


def backdrop(spec):
    if "bg" not in _cache:
        ph = F.clean_photo(spec["photo"])
        if not spec["photo"].startswith("own/"):
            ph = ph.crop((0, int(ph.height * 0.16), ph.width, ph.height))
        im = F.cover(ph, W // 4, H // 4, spec.get("focus", [0.5, 0.4])).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
        im = Image.blend(im, Image.new("RGB", (W, H), F.INK), 0.55)
        L = layer()
        F.logo(L, 60, 70, 0.7, tagline=False)
        F.brush_label(L, spec.get("title", "GYM SKIT"), 0, 210, size=86, seed=11, center=True)
        d = ImageDraw.Draw(L)
        if spec.get("ep"):
            f = F.font("xbold", 38); tw = d.textlength(spec["ep"], font=f)
            d.rounded_rectangle([W - tw - 110, 70, W - 60, 128], radius=29, outline=F.LIME, width=4)
            d.text((W - tw - 85, 76), spec["ep"], font=f, fill=F.LIME)
        for k, c in spec["cast"].items():
            f = F.font("xbold", 40); tw = d.textlength(c["name"], font=f)
            x = POS[k]
            d.rounded_rectangle([x - tw / 2 - 26, CY + SIZE // 2 + 20, x + tw / 2 + 26, CY + SIZE // 2 + 86], radius=33, fill=F.LIME)
            d.text((x - tw / 2, CY + SIZE // 2 + 30), c["name"], font=f, fill=F.INK)
        im.paste(L, (0, 0), L)
        _cache["bg"] = im
    return _cache["bg"].copy()


def bubble(text, who):
    key = ("b", text, who)
    if key in _cache:
        return _cache[key]
    L = layer(); d = ImageDraw.Draw(L)
    f = F.font("black_i", 60)
    words, lines, cur = star_words(text).split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test.replace("*", ""), font=f) > 760 and cur:
            lines.append(cur); cur = w
        else:
            cur = test
    lines.append(cur)
    lh = 78
    bw = max(d.textlength(l.replace("*", ""), font=f) for l in lines) + 80
    bh = len(lines) * lh + 50
    x0 = min(max(40, POS[who] - bw / 2), W - 40 - bw)
    y1 = CY - SIZE // 2 - 70
    y0 = y1 - bh
    d.rounded_rectangle([x0, y0, x0 + bw, y1], radius=36, fill=(255, 255, 255))
    tx = POS[who]
    d.polygon([(tx - 30, y1 - 2), (tx + 30, y1 - 2), (tx + (-10 if who == "A" else 10), y1 + 46)], fill=(255, 255, 255))
    yy = y0 + 25
    for ln in lines:
        x = x0 + (bw - d.textlength(ln.replace("*", ""), font=f)) / 2
        for i, part in enumerate(ln.split("*")):
            if not part:
                continue
            pw = d.textlength(part, font=f)
            if i % 2 == 1:
                d.rounded_rectangle([x - 6, yy + 4, x + pw + 6, yy + lh - 8], radius=10, fill=F.LIME)
            d.text((x, yy), part, font=f, fill=F.INK)
            x += pw
        yy += lh
    _cache[key] = L
    return L


def chars(img, spec, who, face, t):
    for k, c in spec["cast"].items():
        speaking = k == who
        e = emoji(c["emoji"], SIZE)
        if speaking:
            s = 1 + 0.05 * abs(math.sin(t * 9))
            sz = int(SIZE * s)
            e = e.resize((sz, sz), Image.BILINEAR)
            dy = int(-abs(math.sin(t * 9)) * 14)
        else:
            sz = SIZE
            e = e.copy(); e.putalpha(e.split()[3].point(lambda v: int(v * 0.55)))
            dy = 0
        img.paste(e, (POS[k] - sz // 2, CY - sz // 2 + dy), e)
        if speaking and face:   # reaction badge next to the speaker's head
            k2 = pop((t - 0.15) / 0.3)
            if k2 > 0.05:
                bs = int(150 * k2)
                b = emoji(face, 150).resize((bs, bs), Image.BILINEAR)
                bx = POS[k] + SIZE // 2 - bs // 2 - 10   # bottom-right of the character
                img.paste(b, (bx, CY + SIZE // 2 - bs + 10 + dy), b)


def line_frame(spec, ln, t, gt, total):
    img = backdrop(spec)
    ImageDraw.Draw(img).rectangle([0, 0, int(W * gt / total), 10], fill=F.LIME)
    chars(img, spec, ln["who"], ln.get("face"), t)
    k = pop(t / 0.3)
    if k > 0.03:
        B = bubble(ln["text"], ln["who"])
        if k < 0.999:
            sc = max(0.05, k)
            Bz = B.resize((int(W * sc), int(H * sc)), Image.BILINEAR)
            ox = int(POS[ln["who"]] * (1 - sc)); oy = int((CY - SIZE // 2) * (1 - sc))
            img.paste(Bz, (ox, oy), Bz)
        else:
            img.paste(B, (0, 0), B)
    return img


def lesson_frame(spec, ls, t, gt, total):
    img = F.dark_canvas(W, H)
    F.logo(img, 120, 300, 1.15)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, int(W * gt / total), 10], fill=F.LIME)
    if "les1" not in _cache:
        L = layer()
        F.brush_label(L, ls.get("head", "THE LESSON"), 0, 560, size=96, seed=13, center=True)
        F.rich_text(L, ls["text"], 0, 740, F.font("black_i", 78), W - 160, center=True, gap=1.1)
        _cache["les1"] = L
    anim_paste(img, _cache["les1"], 0, t, dx=0)
    if ls.get("tag") and t > 0.6:
        if "les2" not in _cache:
            L = layer(); d2 = ImageDraw.Draw(L)
            f = F.font("xbold", 50); head = "COMMENT YOUR PICK"
            d2.text(((W - d2.textlength(head, font=f)) / 2, 1080), head, font=f, fill=F.WHITE)
            F.brush_label(L, ls["tag"], 0, 1160, size=110 if len(ls["tag"]) <= 12 else 84, seed=14, center=True)
            f2 = F.font("xbold", 46)
            d2.text(((W - d2.textlength(F.HANDLE, font=f2)) / 2, 1660), F.HANDLE, font=f2, fill=F.LIME)
            _cache["les2"] = L
        anim_paste(img, _cache["les2"], 0.6, t, dx=0)
    return img


def main():
    spec = json.load(open(sys.argv[1]))
    out, cover = sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None
    lines, ls = spec["lines"], spec["lesson"]
    total = sum(l["dur"] for l in lines) + ls["dur"]
    cuts, acc, vo = [], 0.0, []
    for l in lines:
        cuts.append(acc)
        vo.append({"t": round(acc + 0.15, 2), "text": l["vo"], "voice": spec["cast"][l["who"]].get("voice", "rohan")})
        acc += l["dur"]
    cuts.append(acc)
    if ls.get("vo"):
        vo.append({"t": round(acc + 0.1, 2), "text": ls["vo"], "voice": spec.get("narrator", "rohan")})
    json.dump({"voice": "rohan", "speed": 1.05, "subs": False, "music_vol": 0.16, "lines": vo},
              open(out + ".vo.json", "w"), ensure_ascii=False, indent=1)
    wav = out + ".wav"
    make_audio(wav, total, cuts)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", wav, "-shortest", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    gt = 0.0
    for l in lines:
        for i in range(int(round(l["dur"] * FPS))):
            p.stdin.write(line_frame(spec, l, i / FPS, gt + i / FPS, total).tobytes())
        gt += l["dur"]
    for i in range(int(round(ls["dur"] * FPS))):
        p.stdin.write(lesson_frame(spec, ls, i / FPS, gt + i / FPS, total).convert("RGB").tobytes())
    p.stdin.close(); p.wait(); os.remove(wav)
    if cover:
        line_frame(spec, lines[0], 0.6, 0.01, total).save(cover, "JPEG", quality=92)
    print("ok", out, f"{total:.1f}s")


if __name__ == "__main__":
    main()
