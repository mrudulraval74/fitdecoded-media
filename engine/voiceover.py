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
A line may set its own "voice" (e.g. two characters in a skit).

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


def load_voice(name):
    name = ALIAS.get(name, name)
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


def synth(voice, text, path, speed):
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


def build(spec, tmp):
    names = {ln.get("voice", spec.get("voice", DEFAULT_VOICE)) for ln in spec["lines"]}
    names = {ALIAS.get(n, n) for n in names}
    ensure_deps(kokoro=any(n in KOKORO for n in names), piper=any(n not in KOKORO for n in names))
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
        d = synth(voice, ln["text"], p, sp)
        start = max(float(ln.get("t", prev_end)), prev_end + 0.08)
        nxt = float(L[i + 1]["t"]) if i + 1 < len(L) and "t" in L[i + 1] else None
        if nxt is not None and start + d > nxt - 0.05:
            f = min(1.25, d / max(0.3, nxt - 0.05 - start))
            if f > 1.0:
                d = synth(voice, ln["text"], p, sp * f)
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
    end = max(vdur, lines[-1][1] + lines[-1][2] + 0.4)
    hold = max(0.0, end - vdur)
    args = ["ffmpeg", "-y", "-loglevel", "error", "-i", inp]
    for p, *_ in lines:
        args += ["-i", p]
    vf = f"tpad=stop_mode=clone:stop_duration={hold:.2f}" if hold > 0 else "null"
    if spec.get("subs", True):
        ass = os.path.join(tmp, "s.ass")
        write_ass(lines, ass, int(spec.get("sub_y", 1500)))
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
    for _, st, d, text, _y in lines:
        print(f"  {st:5.2f}-{st + d:5.2f}  {text}")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "measure":
        spec = json.load(open(sys.argv[2], encoding="utf-8"))
        for p, st, d, text, _ in build(spec, tempfile.mkdtemp()):
            print(f"{st:5.2f}  {d:4.2f}s  {text}")
    elif len(sys.argv) == 5 and sys.argv[1] == "mix":
        mix(sys.argv[2], json.load(open(sys.argv[3], encoding="utf-8")), sys.argv[4])
    else:
        sys.exit(__doc__)
