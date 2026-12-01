# Builds a Reel (1080x1920, 30 fps, H.264 + AAC) in the Nov/Dec Reel style.
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
FD = os.environ.get("FONTS", "/home/user/ig/fonts")
def F(w, s): return ImageFont.truetype(f"{FD}/m{w}.woff", s)
NAVY = (11, 30, 58); BLUE = (47, 127, 240); LB = (95, 163, 255); WHITE = (255, 255, 255); TRK = (20, 48, 84); DARK = "0x101010"
W, H = 1080, 1920
def wrap(d, t, f, mw):
    out = []
    for para in t.split("\n"):
        cur = ""
        for w in para.split(" "):
            x = (cur + " " + w).strip()
            if d.textlength(x, font=f) <= mw: cur = x
            else: out.append(cur); cur = w
        out.append(cur)
    return out
def ctext(d, y, t, f, fill, lh):
    for ln in t:
        d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=fill); y += lh
    return y
def base(prog):
    im = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(im); f = F(800, 46)
    a, b, c = "RCM", "A", "XIS"; tw = d.textlength(a + b + c, font=f); x = (W - tw) / 2
    d.text((x, 118), a, font=f, fill=WHITE); x += d.textlength(a, font=f)
    d.text((x, 118), b, font=f, fill=BLUE); x += d.textlength(b, font=f)
    d.text((x, 118), c, font=f, fill=WHITE)
    d.rounded_rectangle((90, 1640, 990, 1652), radius=6, fill=TRK)
    if prog > 0: d.rounded_rectangle((90, 1640, 90 + int(900 * prog), 1652), radius=6, fill=LB)
    fo = F(700, 40); t = "Follow @rcm.axis"; d.text(((W - d.textlength(t, font=fo)) / 2, 1712), t, font=fo, fill=LB)
    return im, d
def title_card(kicker, title, prog):
    im, d = base(prog); fk = F(800, 34); tw = d.textlength(kicker, font=fk)
    d.rounded_rectangle(((W - tw) / 2 - 36, 560, (W + tw) / 2 + 36, 640), radius=40, fill=BLUE)
    d.text(((W - tw) / 2, 579), kicker, font=fk, fill=WHITE)
    ft = F(800, 78); ctext(d, 720, wrap(d, title, ft, 860), ft, WHITE, 104); return im
def card(head, body, prog):
    im, d = base(prog); fh = F(800, 74); fb = F(500, 46)
    hl = wrap(d, head, fh, 880); bl = wrap(d, body, fb, 840)
    hgt = len(hl) * 96 + 40 + len(bl) * 64; y = 920 - hgt // 2
    y = ctext(d, y, hl, fh, LB, 96); d.rounded_rectangle((W / 2 - 70, y + 4, W / 2 + 70, y + 14), radius=5, fill=BLUE)
    ctext(d, y + 40, bl, fb, WHITE, 64); return im
def end_card():
    im, d = base(1.0); ft = F(800, 82); ctext(d, 800, ["Follow", "@rcm.axis"], ft, WHITE, 108)
    fb = F(500, 46); ctext(d, 1040, ["One RCM tip a day"], fb, (225, 232, 245), 60); return im
def build(out, kicker, title, slides, audio, tmp):
    os.makedirs(tmp, exist_ok=True); n = len(slides) + 2; frames = []
    frames.append((title_card(kicker, title, 0.0), 2.6))
    for i, (h, b) in enumerate(slides):
        dur = 3.6 if "Pause and answer" in b else (2.6 if h in ("Answer",) else 3.4)
        frames.append((card(h, b, (i + 1) / (n - 1)), dur))
    frames.append((end_card(), 2.6))
    parts = []
    for i, (im, dur) in enumerate(frames):
        png = f"{tmp}/f{i}.png"; mp = f"{tmp}/p{i}.mp4"; im.save(png)
        vf = f"fade=t=in:st=0:d=0.3:color={DARK},fade=t=out:st={dur-0.3:.2f}:d=0.3:color={DARK},format=yuv420p"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", f"{dur}", "-i", png, "-vf", vf,
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-r", "30", mp], check=True)
        parts.append(mp)
    lst = f"{tmp}/list.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    total = sum(d for _, d in frames)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", audio,
                    "-filter_complex", f"[1:a]atrim=0:{total},afade=t=out:st={total-1.5:.2f}:d=1.5[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
                    "-movflags", "+faststart", out], check=True)
    return total
