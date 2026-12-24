"""Finish roti video: join chunks, grade, stage/ingredient labels (no explainer
narration), procedural kitchen SFX + light music, loudness -14 LUFS."""
import sys, subprocess, glob, os, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
W_, H_, FPS, TOTAL = 1080, 1920, 30, 3000

# (start_f, end_f, stage banner, big label, small label)
LABELS = [
    (0, 75, "", "How to Make Homemade Bread", "Complete Baking Tutorial"),
    (75, 123, "1 · BAHAN", "Tepung protein tinggi", "500 g"),
    (123, 171, "1 · BAHAN", "Air hangat", "300 ml"),
    (171, 219, "1 · BAHAN", "Ragi instan", "7 g"),
    (219, 267, "1 · BAHAN", "Gula", "50 g"),
    (267, 315, "1 · BAHAN", "Garam", "8 g"),
    (315, 363, "1 · BAHAN", "Susu bubuk", "20 g"),
    (363, 411, "1 · BAHAN", "Mentega", "40 g"),
    (411, 480, "1 · BAHAN", "Telur", "1 butir"),
    (480, 555, "2 · CAMPUR", "Tepung 500 g", "ke mangkuk mixer"),
    (555, 615, "2 · CAMPUR", "Gula 50 g + susu bubuk 20 g", ""),
    (615, 660, "2 · CAMPUR", "Ragi instan 7 g", ""),
    (660, 722, "2 · CAMPUR", "Telur 1 butir", ""),
    (722, 782, "2 · CAMPUR", "Air hangat 300 ml", "sedikit-sedikit"),
    (782, 828, "2 · CAMPUR", "Mixer kecepatan rendah", ""),
    (828, 872, "2 · CAMPUR", "Garam 8 g + mentega 40 g", ""),
    (872, 900, "2 · CAMPUR", "Kecepatan naik", "adonan lembut"),
    (900, 1140, "3 · ULENI", "Tekan · lipat · putar", "sampai elastis"),
    (1140, 1235, "3 · ULENI", "Tes windowpane", "tipis, tidak robek"),
    (1235, 1260, "3 · ULENI", "Bulatkan adonan", ""),
    (1260, 1365, "4 · FERMENTASI 1", "Mangkuk oles minyak", ""),
    (1365, 1425, "4 · FERMENTASI 1", "Tutup kain", "60-90 menit"),
    (1425, 1530, "4 · FERMENTASI 1", "60-90 menit", "mengembang 2x lipat"),
    (1530, 1560, "4 · FERMENTASI 1", "Mengembang 2x lipat", ""),
    (1560, 1620, "5 · BENTUK", "Tekan, buang gas", ""),
    (1620, 1680, "5 · BENTUK", "Bagi sesuai loyang", ""),
    (1680, 1770, "5 · BENTUK", "Pipihkan persegi panjang", ""),
    (1770, 1860, "5 · BENTUK", "Gulung rapi", ""),
    (1860, 1920, "5 · BENTUK", "Loyang oles mentega", "masukkan gulungan"),
    (1920, 1980, "6 · FERMENTASI 2", "Tutup kain", "30-60 menit"),
    (1980, 2100, "6 · FERMENTASI 2", "30-60 menit", "naik dekat atas loyang"),
    (2100, 2160, "6 · FERMENTASI 2", "Siap dipanggang", ""),
    (2160, 2255, "7 · PANGGANG", "Oven 180°C", "panaskan dulu"),
    (2255, 2385, "7 · PANGGANG", "Masukkan loyang", "180°C"),
    (2385, 2490, "7 · PANGGANG", "180°C · 25-35 menit", "cokelat keemasan"),
    (2490, 2580, "7 · PANGGANG", "Keluarkan loyang", "sarung tangan tahan panas"),
    (2580, 2685, "8 · PENDINGINAN", "Cooling rack", "biarkan dingin"),
    (2685, 2820, "8 · PENDINGINAN", "Potong pisau roti", "dalamnya lembut berpori"),
    (2820, 2945, "9 · HASIL AKHIR", "Roti tawar homemade", "lembut berpori"),
    (2945, 3000, "9 · HASIL AKHIR", "Selamat menikmati!", ""),
]

FONT_CANDS = ["/usr/share/fonts/truetype/montserrat/Montserrat-ExtraBold.ttf",
              "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
F = next((p for p in FONT_CANDS if os.path.exists(p)), None)
assert F, "no label font found"
print("font", F)
def font_at(size):
    f = ImageFont.truetype(F, size)
    try: f.set_variation_by_name("ExtraBold")
    except Exception: pass
    return f
def fit_font(text, max_w, start):
    size = start
    while size > 30:
        f = font_at(size)
        if ImageDraw.Draw(Image.new("RGB", (8, 8))).textlength(text, font=f) <= max_w:
            return f
        size -= 4
    return font_at(size)

cache = {}
def label_img(stage, big, small):
    key = (stage, big, small)
    if key in cache: return cache[key]
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if stage:
        f = fit_font(stage, 760, 54)
        tw = d.textlength(stage, font=f)
        d.rounded_rectangle([48, 56, 48 + tw + 56, 148], 46, fill=(46, 32, 24, 215))
        d.text((48 + 28 + tw / 2, 102), stage, font=f, fill="#FFD9A0", anchor="mm")
    fb = fit_font(big, 940, 84 if len(big) < 26 else 68)
    tw = d.textlength(big, font=fb)
    y0 = 1560 if small else 1590
    d.rounded_rectangle([(W_ - tw) / 2 - 42, y0, (W_ + tw) / 2 + 42, y0 + 128], 40, fill=(255, 248, 235, 232))
    d.text((W_ / 2, y0 + 64), big, font=fb, fill="#3A2415", anchor="mm")
    if small:
        fs = fit_font(small, 860, 58)
        tw2 = d.textlength(small, font=fs)
        d.rounded_rectangle([(W_ - tw2) / 2 - 36, y0 + 146, (W_ + tw2) / 2 + 36, y0 + 248], 36,
                            fill=(46, 32, 24, 215))
        d.text((W_ / 2, y0 + 197), small, font=fs, fill="#FFE9C4", anchor="mm")
    a = np.asarray(im).astype(np.float32)
    cache[key] = (a[..., :3], a[..., 3:] / 255)
    return cache[key]

def overlay(fr, n):
    for a, b, stage, big, small in LABELS:
        if a <= n < b:
            rgb, al = label_img(stage, big, small)
            return fr * (1 - al) + rgb * al
    return fr

yy, xx = np.mgrid[0:H_, 0:W_]
VIG = (1 - 0.16 * (((xx - W_ / 2) / (W_ / 2)) ** 2 * 0.6 + ((yy - H_ / 2) / (H_ / 2)) ** 2 * 0.5)).astype(np.float32)[..., None]
x = np.linspace(0, 1, 256)
LUT = np.clip(255 * (x ** 0.96 + 0.04 * (x ** 0.96 - 0.5) * (1 - abs(2 * x ** 0.96 - 1)) * 2), 0, 255)
def grade(fr):
    fr = np.interp(np.clip(fr, 0, 255), np.arange(256), LUT)
    g = fr.mean(axis=2, keepdims=True)
    fr = g + (fr - g) * 1.1
    return np.clip(fr * VIG, 0, 255)

chunk_files = sorted(glob.glob(f"{R}/ch*_*.mp4"))
print("chunks", len(chunk_files), chunk_files)
assert len(chunk_files) == 20, f"expected 20 chunks, got {len(chunk_files)}"
def frames():
    for c in chunk_files:
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", c, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             stdout=subprocess.PIPE)
        while True:
            b = p.stdout.read(W_ * H_ * 3)
            if len(b) < W_ * H_ * 3: break
            yield np.frombuffer(b, np.uint8).reshape(H_, W_, 3)
        p.wait()
silent = os.path.join(HERE, "silent.mp4")
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                        "-s", f"{W_}x{H_}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-crf", "18", "-preset", "medium",
                        "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
n = 0
for fr in frames():
    if n >= TOTAL: break
    out = overlay(grade(fr.astype(np.float32)), n)
    enc.stdin.write(np.clip(out, 0, 255).astype(np.uint8).tobytes()); n += 1
enc.stdin.close(); assert enc.wait() == 0
print("video frames", n, "expected", TOTAL); assert n == TOTAL

# ---- procedural kitchen SFX + light music (own, numpy; no narration)
SR = 44100; N = int(TOTAL / FPS * SR) + SR; rng = np.random.default_rng(7)
def T(f): return int(f / FPS * SR)
def lp(x, k): return np.convolve(x, np.ones(k) / k, "same")
sfx = np.zeros(N)
def put(f, x, g=1.0):
    i = T(f); m = min(len(x), N - i); sfx[i:i + m] += x[:m] * g
def noise_burst(dur, k, decay=0.12):
    n = int(dur * SR); t = np.arange(n) / SR
    return lp(rng.standard_normal(n), k) * np.exp(-t / decay) * 3
def thud(f0=72):
    n = int(0.28 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (f0 * t + 20 * (1 - np.exp(-t / 0.08)))) * np.exp(-t / 0.11)
def clack(f0=900):
    n = int(0.14 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f0 * t) + 0.5 * np.sin(2 * np.pi * f0 * 2.4 * t)) * np.exp(-t / 0.03)
def ding(f0=1318):
    n = int(1.1 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f0 * t) + 0.4 * np.sin(2 * np.pi * f0 * 2.01 * t)) * np.exp(-t / 0.4)
def pop(f0=660):
    n = int(0.16 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f0 * t * (1 + 0.5 * np.exp(-t * 30))) * np.exp(-t / 0.05)
# ingredient presents: soft pops
for i in range(8): put(87 + i * 48, pop(520 + i * 40), 0.35)
# pours
for f, dur in ((505, 1.5), (560, 1.2), (585, 1.0), (730, 1.6)):
    put(f, noise_burst(dur, 24, 0.5), 0.5)
for f in range(620, 656, 4): put(f, clack(2400), 0.12)          # yeast sprinkle ticks
put(672, clack(1500), 0.8); put(678, noise_burst(0.3, 8, 0.08), 0.5)  # egg crack
# mixer hum, low then faster
for f0, f1, f_hz, g in ((790, 828, 58, 0.5), (828, 900, 74, 0.55)):
    n = T(f1) - T(f0); t = np.arange(n) / SR
    hum = (np.sin(2 * np.pi * f_hz * t) + 0.5 * np.sin(2 * np.pi * f_hz * 2 * t)
           + lp(rng.standard_normal(n), 30) * 1.6) * np.minimum(1, t / 0.25) * np.minimum(1, (n / SR - t) / 0.25)
    put(f0, hum, g)
for f in range(906, 1140, 24): put(f, thud(), 0.55)              # kneading
put(1185, noise_burst(0.7, 60, 0.25), 0.3)                      # windowpane stretch
for f in (1240, 1252): put(f, thud(90), 0.4)                     # rounding
for f in (1380, 1940): put(f, noise_burst(0.9, 90, 0.3), 0.45)   # cloth
for f in range(1430, 1530, 15): put(f, clack(2000), 0.14)        # clock ticks ferm 1
for f in range(1985, 2100, 15): put(f, clack(2000), 0.14)        # clock ticks ferm 2
put(1540, pop(880), 0.5); put(2115, pop(880), 0.5)               # reveal
for f in range(1566, 1620, 18): put(f, thud(66), 0.6)            # degas press
for f in (1645, 1665): put(f, clack(700), 0.6)                   # scraper
for f in range(1686, 1770, 15): put(f, noise_burst(0.45, 70, 0.18), 0.4)  # rolling pin
for f in (1800, 1830, 1860): put(f, thud(84), 0.35)              # rolling up
put(2200, clack(1100), 0.6)                                      # oven knob
for f in (2345, 2425, 2520, 2600): put(f, clack(420), 0.8); put(f, thud(58), 0.6)  # oven door
put(2490, ding(1568), 0.55)                                      # oven timer ding
for f in range(2692, 2820, 18): put(f, noise_burst(0.4, 14, 0.14), 0.45)  # knife slicing
put(2860, ding(1175), 0.4); put(2975, ding(1568), 0.45); put(2985, pop(990), 0.4)
# light cheerful pluck music, major pentatonic
music = np.zeros(N); scale = [261.6, 293.7, 329.6, 392.0, 440.0, 523.3]
mel = [0, 2, 4, 2, 3, 2, 1, 2, 0, 2, 4, 5, 4, 2, 1, 0]
step = 0.42
for i in range(int(TOTAL / FPS / step)):
    f0 = scale[mel[i % len(mel)]]; n = int(0.7 * SR); t = np.arange(n) / SR
    note = (np.sin(2 * np.pi * f0 * t) + 0.35 * np.sin(2 * np.pi * f0 * 2 * t)) * np.exp(-t / 0.3)
    j = int(i * step * SR)
    if j >= N: break
    m = min(n, N - j); music[j:j + m] += note[:m] * 0.42
    if i % 4 == 0:
        bf = scale[mel[i % len(mel)]] / 2; n2 = int(1.5 * SR); t2 = np.arange(n2) / SR
        bass = np.sin(2 * np.pi * bf * t2) * np.exp(-t2 / 0.7)
        m2 = min(n2, N - j); music[j:j + m2] += bass[:m2] * 0.4
def save_wav(name, x):
    x = x[:T(TOTAL)]; x = x / (np.abs(x).max() + 1e-9) * 0.9
    with wave.open(name, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
save_wav(os.path.join(HERE, "sfx.wav"), sfx)
save_wav(os.path.join(HERE, "music.wav"), music)
dur = TOTAL / FPS
fc = (f"[1:a]aresample=44100,volume=-15dB,afade=t=out:st={dur - 1.0:.2f}:d=1.0,apad=whole_dur={dur}[m];"
      f"[2:a]aresample=44100,volume=-8dB,apad=whole_dur={dur}[s];"
      f"[m][s]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.2:LRA=11[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent,
                "-i", os.path.join(HERE, "music.wav"), "-i", os.path.join(HERE, "sfx.wav"),
                "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}", "-movflags", "+faststart", OUT], check=True)
print("done", OUT, len(LABELS), "label cards")
