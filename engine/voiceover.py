"""Hindi voiceover (+ optional burned-in Hindi subtitles) for a finished FitDecoded Reel.

Usage:
  python3 voiceover.py measure VO.json             # print each line's spoken length (s)
  python3 voiceover.py mix IN.mp4 VO.json OUT.mp4  # add voice (+ subs) to a rendered Reel

VO.json:
  {"voice": "omega",            # natural (Kokoro): omega | psi (male), alpha | beta (female)
                                # old names now map to natural voices: rohan->omega, pratham->psi,
                                # priyamvada->alpha; the old robotic Piper voices: "piper:rohan" etc.
   "speed": 1.0,                # 1.0 normal, up to 1.2 faster
   "subs": true,                # burn Hindi subtitles in the lower third
   "sub_y": 1500,               # subtitle centre line in px (1920 tall), keep above IG's bottom UI;
                                # a line can override it with its own "sub_y" (e.g. CTA scene)
   "music_vol": 0.22,           # background beat level under the voice
   "lines": [{"t": 0.15, "text": "क्या गुड़ चीनी से हेल्दी है?"}, ...]}
A line may set its own "voice" (e.g. two characters in a skit) and "mood": excited | question |
calm | friendly | normal (default: first line excited, last line friendly, "?" lines question).
Voice order: Microsoft Edge Hindi (Madhur male / Swara female, free, most natural; needs
speech.platform.bing.com allowed) -> Kokoro if Edge is unreachable. Force Kokoro with "kokoro:omega".

Text must be Devanagari (English words written in Devanagari: प्रोटीन, कैलोरी).
Each line starts at "t" (seconds, normally a scene start). If a line would run into the
next one it is sped up (max 1.25x), then shifted later; if the voice ends after the video,
the last frame is held so nothing is cut. Voices: Kokoro-82M Hindi (natural, default) or
Piper hi_IN (older, robotic); open models fetched once from GitHub releases into engine/voices/.
"""
import json, os, subprocess, sys, tarfile, tempfile, urllib.request, wave

HERE = os.path.dirname(os.path.abspath(__file__))
VDIR = os.path.join(HERE, "voices")
URL = "https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-hi_IN-{v}-medium.tar.bz2"
FONT_DIR = "/usr/share/fonts/truetype/google-fonts"   # Poppins has Devanagari glyphs


KOKORO = {"omega": "hm_omega", "psi": "hm_psi", "alpha": "hf_alpha", "beta": "hf_beta"}
KURL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
DEFAULT_VOICE = "omega"
ALIAS = {"rohan": "omega", "pratham": "psi", "priyamvada": "alpha"}   # owner 2026-12-17: Piper too robotic


def pip(pkg):
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", pkg], check=True)


def ensure_deps(kokoro=True, piper=False):
    if kokoro:
        try:
            import kokoro_onnx, soundfile  # noqa
        except ImportError:
            pip("kokoro-onnx"); pip("soundfile")
    if piper:
        try:
            import piper  # noqa
        except ImportError:
            pip("piper-tts")


class KVoice:
    """Kokoro voice with the same use as a Piper voice in build()."""
    _k = None

    def __init__(self, name):
        self.name = KOKORO[name]
        if KVoice._k is None:
            from kokoro_onnx import Kokoro
            os.makedirs(VDIR, exist_ok=True)
            files = []
            for f in ("kokoro-v1.0.int8.onnx", "voices-v1.0.bin"):
                fp = os.path.join(VDIR, f)
                if not os.path.exists(fp):
                    subprocess.run(["curl", "-fsSL", "-o", fp + ".part", KURL + f], check=True)
                    os.rename(fp + ".part", fp)
                files.append(fp)
            KVoice._k = Kokoro(*files)


# Microsoft Edge neural Hindi voices (free, most natural). They need speech.platform.bing.com allowed
# in the claude.ai network settings; if unreachable, the Kokoro voice of the same name is used.
EDGE = {"omega": ("hi-IN-MadhurNeural", 0), "psi": ("hi-IN-MadhurNeural", -12),
        "alpha": ("hi-IN-SwaraNeural", 0), "beta": ("hi-IN-SwaraNeural", -10),   # (voice, pitch Hz)
        # conversational multilingual voices (speak Hindi with more feeling)
        "brian": ("en-US-BrianMultilingualNeural", 0), "andrew": ("en-US-AndrewMultilingualNeural", 0),
        "ava": ("en-US-AvaMultilingualNeural", 0), "emma": ("en-US-EmmaMultilingualNeural", 0)}
MOODS = {"excited": (10, 16), "question": (4, 10), "curious": (2, 12), "dramatic": (-14, -10),
         "calm": (-6, -4), "serious": (-8, -12), "happy": (8, 14), "friendly": (3, 8), "normal": (0, 0)}  # (rate %, pitch Hz)
GAP = {"dramatic": 0.35, "question": 0.22, "curious": 0.22, "excited": 0.14}   # pause after the sentence


def auto_mood(i, n, text):
    """Pick a feeling for a sentence from how it is written (a sentence may start with {mood})."""
    t = text.strip()
    if i == n - 1:
        return "friendly"
    if "..." in t or "…" in t or t.startswith(("रुको", "सुनो", "देखो", "सच बताऊँ", "लेकिन रुको")):
        return "dramatic"
    if t.startswith(("क्योंकि", "असल में", "दरअसल")):
        return "serious"
    if t.endswith("?"):
        return "curious" if i == 0 else "question"
    if t.endswith("!"):
        return "excited" if i == 0 else "happy"
    return "normal"


def build_emotive(spec, tmp, voice, pitch):
    """Script spoken sentence by sentence, each with its own feeling (speed/pitch), joined with
    natural pauses into one take (owner 2026-12-17: "feeling is missing, make it realistic")."""
    import re
    raw = spec["script"].replace("…", "...")
    parts = [x.strip() for x in re.split(r"(?<=[।!?])\s+|(?<=\.\.\.)\s+", raw) if x.strip()]
    sp = float(spec.get("speed", 1.0))
    t0, t, segs, subs = float(spec.get("t", 0.1)), 0.0, [], []
    for i, x in enumerate(parts):
        m = re.match(r"\{(\w+)\}\s*", x)
        mood = m.group(1) if m else auto_mood(i, len(parts), x)
        x = x[m.end():] if m else x
        f = os.path.join(tmp, f"e{i}.wav")
        d = edge_say(voice, x, f, sp, pitch, mood)
        segs.append((f, t))
        subs.append((None, t0 + t, d, x.replace("...", "…"), spec.get("cta_sub_y") if i == len(parts) - 1 else None))
        t += d + GAP.get(mood, 0.15)
    out = os.path.join(tmp, "script.wav")
    ins, fc = [], []
    for k, (f, st) in enumerate(segs):
        ins += ["-i", f]
        fc.append(f"[{k}:a]aformat=sample_rates=44100:channel_layouts=mono,adelay={int(st*1000)}[s{k}]")
    fc.append("".join(f"[s{k}]" for k in range(len(segs))) + f"amix=inputs={len(segs)}:normalize=0:duration=longest,"
              # a touch of warmth + small room so it sounds recorded, not synthetic
              "highpass=f=70,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1.2:g=1.5,"
              "aecho=0.8:0.6:28|47:0.10|0.06,acompressor=threshold=-18dB:ratio=2.5:attack=8:release=120,loudnorm=I=-15:TP=-1.5:LRA=9[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fc), "-map", "[o]",
                    "-ar", "44100", out], check=True)
    return [(out, t0, dur(out), None, None)] + subs

_EDGE_OK = None


class EVoice:
    def __init__(self, name):
        self.name, self.pitch = EDGE[name]


def edge_ok():
    global _EDGE_OK
    if _EDGE_OK is None:
        try:
            import edge_tts  # noqa
        except ImportError:
            try:
                pip("edge-tts")
            except Exception:
                _EDGE_OK = False
                return False
        try:
            edge_say("hi-IN-MadhurNeural", "नमस्ते", os.path.join(tempfile.mkdtemp(), "t.wav"), 1.0, 0, "normal")
            _EDGE_OK = True
        except Exception as e:
            print(f"edge voice unavailable ({type(e).__name__}), using Kokoro", file=sys.stderr)
            _EDGE_OK = False
    return _EDGE_OK


def edge_say(voice, text, path, speed, pitch, mood):
    import asyncio, ssl, edge_tts, edge_tts.communicate as ec
    for ca in (os.environ.get("SSL_CERT_FILE"), "/root/.ccr/ca-bundle.crt"):   # cloud sessions: proxy CA
        if ca and os.path.exists(ca):
            ec.SSL_CTX = ssl.create_default_context(cafile=ca)
            break
    r, ph = MOODS.get(mood, (0, 0))
    rate = int(round((speed - 1) * 100)) + r
    mp3 = path + ".mp3"
    import time
    for attempt in range(5):   # Edge closes some connections at random (rate limit): retry with backoff
        try:
            c = edge_tts.Communicate(text, voice, rate=f"{rate:+d}%", pitch=f"{pitch + ph:+d}Hz")
            asyncio.run(asyncio.wait_for(c.save(mp3), 40))
            break
        except Exception:
            if attempt == 4:
                raise
            time.sleep(3 * (attempt + 1))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp3, "-af",
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.08",
                    "-ar", "44100", path], check=True)
    os.remove(mp3)
    return dur(path)


def load_voice(name):
    name = ALIAS.get(name, name)
    if name.startswith("kokoro:"):
        return KVoice(name[7:])
    if name in EDGE and edge_ok():
        return EVoice(name)
    if name.startswith("piper:"):
        name = name[6:]
    elif name in KOKORO:
        return KVoice(name)
    from piper import PiperVoice
    return PiperVoice.load(model(name))


def model(v):
    d = os.path.join(VDIR, f"vits-piper-hi_IN-{v}-medium")
    onnx = os.path.join(d, f"hi_IN-{v}-medium.onnx")
    if not os.path.exists(onnx):
        os.makedirs(VDIR, exist_ok=True)
        tmp = os.path.join(VDIR, f"{v}.tar.bz2")
        subprocess.run(["curl", "-fsSL", "-o", tmp, URL.format(v=v)], check=True)
        with tarfile.open(tmp) as t:
            t.extractall(VDIR, filter="data")
        os.remove(tmp)
    return onnx


def synth(voice, text, path, speed, mood="normal"):
    if isinstance(voice, EVoice):
        return edge_say(voice.name, text, path, speed, voice.pitch, mood)
    if isinstance(voice, KVoice):
        import soundfile as sf, numpy as np
        a, sr = KVoice._k.create(text, voice=voice.name, speed=min(1.4, speed), lang="hi")
        nz = np.nonzero(np.abs(a) > 0.01)[0]          # trim silence at both ends
        if len(nz):
            a = a[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.08 * sr)]
        sf.write(path, a, sr)
        return len(a) / sr
    from piper import SynthesisConfig
    with wave.open(path, "wb") as w:
        voice.synthesize_wav(text, w, syn_config=SynthesisConfig(length_scale=1.0 / speed))
    with wave.open(path) as w:
        return w.getnframes() / w.getframerate()


def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", path]).decode().strip())


def edge_script(voice, text, path, speed, pitch):
    """One continuous take of the whole script; returns (duration, [(start, dur, sentence)])."""
    import asyncio, ssl, edge_tts, edge_tts.communicate as ec
    for ca in (os.environ.get("SSL_CERT_FILE"), "/root/.ccr/ca-bundle.crt"):
        if ca and os.path.exists(ca):
            ec.SSL_CTX = ssl.create_default_context(cafile=ca)
            break
    rate = int(round((speed - 1) * 100))
    mp3, sents = path + ".mp3", []

    async def run():
        c = edge_tts.Communicate(text, voice, rate=f"{rate:+d}%", pitch=f"{pitch:+d}Hz", boundary="SentenceBoundary")
        with open(mp3, "wb") as f:
            async for ch in c.stream():
                if ch["type"] == "audio":
                    f.write(ch["data"])
                elif ch["type"] in ("SentenceBoundary", "WordBoundary"):
                    sents.append((ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]))
    asyncio.run(asyncio.wait_for(run(), 60))
    lead = sents[0][0] if sents else 0.0          # trim leading silence, keep subtitle times in step
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{max(0, lead - 0.03):.3f}", "-i", mp3, "-af",
                    "areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.1",
                    "-ar", "44100", path], check=True)
    os.remove(mp3)
    off = max(0, lead - 0.03)
    return dur(path), [(a - off, d, t) for a, d, t in sents]


def build_script(spec, tmp):
    """"script" mode: the whole Reel is ONE natural continuous voiceover (owner 2026-12-17:
    line-by-line VO sounded like reading point to point). Subtitles follow each sentence."""
    name = ALIAS.get(spec.get("voice", DEFAULT_VOICE), spec.get("voice", DEFAULT_VOICE))
    if name not in EDGE or not edge_ok():
        # no Microsoft voice: fall back to line mode, one line per sentence
        import re
        parts = [x.strip() for x in re.split(r"(?<=[।!?])\s+", spec["script"]) if x.strip()]
        t0, lines = float(spec.get("t", 0.1)), []
        sp = dict(spec, lines=[{"text": x} for x in parts])
        sp["lines"][0]["t"] = t0
        return build(sp, tmp)
    v, pitch = EDGE[name]
    if spec.get("flow", "emotive") == "emotive":
        return build_emotive(spec, tmp, v, pitch)
    p = os.path.join(tmp, "script.wav")
    d, sents = edge_script(v, spec["script"], p, float(spec.get("speed", 1.0)), pitch)
    t0 = float(spec.get("t", 0.1))
    out = [(p, t0, d, None, None)]
    for i, (a, sd, text) in enumerate(sents):
        nxt = sents[i + 1][0] if i + 1 < len(sents) else d
        out.append((None, t0 + a, max(sd, nxt - a - 0.05), text, spec.get("cta_sub_y") if i == len(sents) - 1 else None))
    return out


def build_recording(spec, tmp):
    """Owner's own voice note (owner 2026-12-17: "Record my own voice"). Cleans the phone
    recording (rumble, hiss, level, silence at both ends) and times the subtitles from the
    pauses in it, matched to the sentences of spec["script"]."""
    import re
    src, out = spec["recording"], os.path.join(tmp, "own.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "44100", "-af",
                    "highpass=f=80,afftdn=nf=-25,"
                    "silenceremove=start_periods=1:start_threshold=-40dB,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-40dB,areverse,"
                    "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150,"
                    "loudnorm=I=-15:TP=-1.5:LRA=9,apad=pad_dur=0.1", out], check=True)
    total = dur(out)
    # speech segments between pauses of >= 0.25 s
    log = subprocess.run(["ffmpeg", "-i", out, "-af", "silencedetect=noise=-35dB:d=0.25", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    segs, cur = [], 0.0
    for a, b in zip(st, en):
        if a - cur > 0.15:
            segs.append((cur, a))
        cur = b
    if total - cur > 0.15:
        segs.append((cur, total))
    sents = [x.strip() for x in re.split(r"(?<=[।!?])\s+|(?<=\.\.\.)\s+", spec.get("script", "")) if x.strip()]
    sents = [re.sub(r"^\{\w+\}\s*", "", x).replace("...", "…") for x in sents]
    t0, subs = float(spec.get("t", 0.1)), []
    if sents and len(segs) >= len(sents):
        # merge the shortest gaps until there is one speech segment per sentence
        while len(segs) > len(sents):
            k = min(range(len(segs) - 1), key=lambda i: segs[i + 1][0] - segs[i][1])
            segs[k:k + 2] = [(segs[k][0], segs[k + 1][1])]
        timed = [(a, b - a) for a, b in segs]
    elif sents:   # fewer pauses than sentences: share the speech time by sentence length
        a0, a1 = (segs[0][0], segs[-1][1]) if segs else (0.0, total)
        L, acc, timed = sum(len(x) for x in sents), a0, []
        for x in sents:
            d = (a1 - a0) * len(x) / L
            timed.append((acc, d)); acc += d
    for i, (x, (a, d)) in enumerate(zip(sents, timed if sents else [])):
        subs.append((None, t0 + a, d, x, spec.get("cta_sub_y") if i == len(sents) - 1 else None))
    return [(out, t0, total, None, None)] + subs


def build(spec, tmp):
    if spec.get("recording") and os.path.exists(spec["recording"]):
        return build_recording(spec, tmp)
    if spec.get("script"):
        return build_script(spec, tmp)
    names = {ln.get("voice", spec.get("voice", DEFAULT_VOICE)) for ln in spec["lines"]}
    names = {ALIAS.get(n, n).replace("kokoro:", "") for n in names}
    ensure_deps(kokoro=any(n in KOKORO for n in names),
                piper=any(n not in KOKORO and n not in EDGE for n in names))
    voices = {}
    def V(name):   # a line may set its own "voice" (skits: two characters)
        if name not in voices:
            voices[name] = load_voice(name)
        return voices[name]
    base = float(spec.get("speed", 1.0))
    lines, prev_end = [], 0.0
    L = spec["lines"]
    for i, ln in enumerate(L):
        p = os.path.join(tmp, f"l{i}.wav")
        voice = V(ln.get("voice", spec.get("voice", DEFAULT_VOICE)))
        sp = float(ln.get("speed", base))   # per-line speed: 2 characters on the same voice sound different
        # mood shapes the tone (Edge voices): hook excited, question lines curious, CTA friendly
        mood = ln.get("mood") or ("excited" if i == 0 else "friendly" if i == len(L) - 1
                                  else "question" if ln["text"].rstrip().endswith("?") else "normal")
        d = synth(voice, ln["text"], p, sp, mood)
        start = max(float(ln.get("t", prev_end)), prev_end + 0.08)
        nxt = float(L[i + 1]["t"]) if i + 1 < len(L) and "t" in L[i + 1] else None
        if nxt is not None and start + d > nxt - 0.05:
            f = min(1.25, d / max(0.3, nxt - 0.05 - start))
            if f > 1.0:
                d = synth(voice, ln["text"], p, sp * f, mood)
        lines.append((p, start, d, ln["text"], ln.get("sub_y")))
        prev_end = start + d
    return lines


def ts(s):
    return f"{int(s // 3600)}:{int(s % 3600 // 60):02d}:{s % 60:05.2f}"


def write_ass(lines, path, y):
    head = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\n\n"
            "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
            "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
            "Alignment, MarginL, MarginR, MarginV, Encoding\n"
            "Style: S,Poppins,62,&H00FFFFFF,&H00FFFFFF,&H00000000,&HA0000000,-1,0,0,0,100,100,0,0,3,14,0,5,90,90,0,1\n\n"
            "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    ev = []
    for _, st, d, text, ly in lines:
        yy = int(ly or y)
        words = text.split()
        chunks = [" ".join(words[k:k + 5]) for k in range(0, len(words), 5)]   # short, readable chunks
        tot = sum(len(c) for c in chunks)
        t = st
        for c in chunks:
            cd = d * len(c) / tot
            ev.append(f"Dialogue: 0,{ts(t)},{ts(t + cd)},S,,0,0,0,,{{\\pos(540,{yy})}}{c}")
            t += cd
    open(path, "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")


def mix(inp, spec, out):
    tmp = tempfile.mkdtemp()
    lines = build(spec, tmp)
    vdur = dur(inp)
    end = max(vdur, max(st + d for _, st, d, *_ in lines) + 0.4)
    subl = [x for x in lines if x[3]]
    lines = [x for x in lines if x[0]]
    hold = max(0.0, end - vdur)
    args = ["ffmpeg", "-y", "-loglevel", "error", "-i", inp]
    for p, *_ in lines:
        args += ["-i", p]
    vf = f"tpad=stop_mode=clone:stop_duration={hold:.2f}" if hold > 0 else "null"
    if spec.get("subs", True):
        ass = os.path.join(tmp, "s.ass")
        write_ass(subl, ass, int(spec.get("sub_y", 1500)))
        vf += f",ass={ass}:fontsdir={FONT_DIR}:shaping=complex"   # complex = correct Devanagari matras
    has_a = b"audio" in subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type",
                                                 "-of", "csv=p=0", inp])
    mv = float(spec.get("music_vol", 0.22))
    fc = [f"[0:v]{vf}[v]"]
    parts = []
    for i, (_, st, *_r) in enumerate(lines):
        ms = int(st * 1000)
        fc.append(f"[{i + 1}:a]aresample=44100,aformat=channel_layouts=stereo,adelay={ms}|{ms},volume=1.6[a{i}]")
        parts.append(f"[a{i}]")
    if has_a:
        fc.append(f"[0:a]aresample=44100,aformat=channel_layouts=stereo,volume={mv},apad=whole_dur={end:.2f}[m]")
        parts.append("[m]")
    fc.append("".join(parts) + f"amix=inputs={len(parts)}:normalize=0:duration=longest,"
              f"atrim=0:{end:.2f},alimiter=limit=0.95[a]")
    args += ["-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", f"{end:.2f}",
             "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", out]
    subprocess.run(args, check=True)
    print(f"voiceover: {len(lines)} lines, video {vdur:.1f}s -> {end:.1f}s")
    for _, st, d, text, _y in subl:
        print(f"  {st:5.2f}-{st + d:5.2f}  {text}")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "measure":
        spec = json.load(open(sys.argv[2], encoding="utf-8"))
        for p, st, d, text, _ in build(spec, tempfile.mkdtemp()):
            print(f"{st:5.2f}  {d:4.2f}s  {text or '(whole script take)'}")
    elif len(sys.argv) == 5 and sys.argv[1] == "mix":
        mix(sys.argv[2], json.load(open(sys.argv[3], encoding="utf-8")), sys.argv[4])
    else:
        sys.exit(__doc__)
