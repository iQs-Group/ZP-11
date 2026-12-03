"""Render 10 light-background social-preview options -> ../options/opt01..opt10.png + contact sheet."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, S = 1280, 640, 2
F = r'C:\Windows\Fonts'; fnt = lambda n, s: ImageFont.truetype(os.path.join(F, n), int(s * S))
B, SB, R = 'segoeuib.ttf', 'seguisb.ttf', 'segoeui.ttf'
NAVY, BLUE, SKY, INK, MUTED, LINE = (11, 22, 64), (0, 67, 253), (55, 198, 255), (17, 24, 39), (90, 100, 115), (226, 232, 240)
GREEN, GOLD = (16, 150, 72), (196, 140, 20)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'options'); os.makedirs(OUT, exist_ok=True)
TAG = 'A fail-closed release gate with an Ed25519-signed Proof-Pack.'
def canvas(bg='white'): im = Image.new('RGB', (W * S, H * S), bg); return im, ImageDraw.Draw(im)
def P(*v): return [x * S for x in v]
def T(d, xy, s, f, size, fill, anchor='la'): d.text(P(*xy), s, font=fnt(f, size), fill=fill, anchor=anchor)
def pill(d, x, y, s, bg, fg, size=24, anchor='l'):
    f = fnt(B, size); tw = d.textlength(s, font=f) / S; h = size * 2
    x0 = x - (tw + 44) / 2 if anchor == 'c' else x
    d.rounded_rectangle(P(x0, y, x0 + tw + 44, y + h), radius=h / 2 * S, fill=bg); d.text(P(x0 + 22, y + h / 2), s, font=f, fill=fg, anchor='lm')
def shield(d, cx, cy, k, col, chk='white'):
    pts = [(cx, cy - 62 * k), (cx + 52 * k, cy - 40 * k), (cx + 52 * k, cy + 8 * k), (cx, cy + 66 * k), (cx - 52 * k, cy + 8 * k), (cx - 52 * k, cy - 40 * k)]
    d.polygon([(x * S, y * S) for x, y in pts], fill=col)
    d.line([((cx - 24 * k) * S, (cy + 2 * k) * S), ((cx - 6 * k) * S, (cy + 22 * k) * S), ((cx + 28 * k) * S, (cy - 18 * k) * S)], fill=chk, width=int(11 * k * S), joint='curve')
def tick(d, cx, cy, k, col='white'):
    d.line([((cx-10*k)*S,(cy+1*k)*S),((cx-3*k)*S,(cy+9*k)*S),((cx+11*k)*S,(cy-8*k)*S)], fill=col, width=int(3.2*k*S), joint='curve')
def ring(d, cx, cy, r, w, col, last):
    for i in range(11):
        a0 = -90 + i * 360 / 11 + 3; d.arc(P(cx - r, cy - r, cx + r, cy + r), a0, a0 + 360 / 11 - 6, fill=last if i == 10 else col, width=int(w * S))
def footer(d, y=594, col=INK, acc=BLUE, line=LINE):
    d.line(P(80, y - 32, W - 80, y - 32), fill=line, width=2 * S)
    T(d, (80, y), 'Invented by Naquib Hatami', SB, 22, col, 'lm'); T(d, (W - 80, y), 'zp11.org  ·  MIT License', SB, 22, acc, 'rm')
def grad_bar(d, y0, y1, c0=BLUE, c1=SKY):
    for x in range(W * S):
        t = x / (W * S); d.line([(x, y0 * S), (x, y1 * S)], fill=tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3)))
def save(im, n): im.resize((W, H), Image.LANCZOS).save(os.path.join(OUT, f'opt{n:02d}.png'), optimize=True)

# 1 Ring emblem right (current)
im, d = canvas(); grad_bar(d, 0, 8)
T(d, (80, 92), 'THE ZERO-POINT STANDARD', SB, 20, BLUE); T(d, (80, 122), 'ProofGate', B, 92, NAVY); T(d, (80, 228), 'ZP-11', B, 92, BLUE)
T(d, (80, 362), 'A fail-closed release gate with an', R, 30, INK); T(d, (80, 402), 'Ed25519-signed Proof-Pack.', R, 30, INK)
pill(d, 80, 464, 'No evidence, no merge.', NAVY, 'white'); ring(d, 1030, 320, 150, 18, BLUE, SKY)
d.ellipse(P(930, 220, 1130, 420), fill='white', outline=LINE, width=2 * S); shield(d, 1030, 320, 1, NAVY); footer(d); save(im, 1)

# 2 Centered, emblem on top
im, d = canvas(); ring(d, 640, 140, 70, 10, BLUE, SKY); shield(d, 640, 140, .62, NAVY)
T(d, (640, 290), 'ProofGate ZP-11', B, 84, NAVY, 'mm'); T(d, (640, 370), TAG, R, 28, MUTED, 'mm')
pill(d, 640, 420, 'No evidence, no merge.', BLUE, 'white', anchor='c'); footer(d); save(im, 2)

# 3 Navy side rail with zone list, white main
im, d = canvas(); d.rectangle(P(0, 0, 300, H), fill=NAVY)
for i in range(11):
    y = 70 + i * 46; d.rounded_rectangle(P(40, y, 74, y + 32), radius=8 * S, fill=SKY if i == 10 else BLUE)
    T(d, (57, y + 16), str(i + 1), B, 16, 'white', 'mm'); T(d, (90, y + 16), 'Zone ' + str(i + 1) + (' — signed' if i == 10 else ' — verified'), SB, 18, (200, 214, 255), 'lm')
T(d, (360, 110), 'THE ZERO-POINT STANDARD', SB, 20, BLUE); T(d, (360, 140), 'ProofGate', B, 90, NAVY); T(d, (360, 244), 'ZP-11', B, 90, BLUE)
T(d, (360, 380), 'A fail-closed release gate with an', R, 28, INK); T(d, (360, 418), 'Ed25519-signed Proof-Pack.', R, 28, INK)
pill(d, 360, 478, 'No evidence, no merge.', NAVY, 'white')
T(d, (360, 598), 'Invented by Naquib Hatami', SB, 20, INK, 'lm'); T(d, (W - 60, 598), 'zp11.org · MIT License', SB, 20, BLUE, 'rm'); save(im, 3)

# 4 Giant watermark "11"
im, d = canvas(); T(d, (W + 40, H / 2 + 30), '11', B, 640, (238, 243, 255), 'rm')
T(d, (80, 120), 'ProofGate', B, 100, NAVY); T(d, (80, 236), 'ZP-11', B, 100, BLUE)
T(d, (80, 380), TAG, R, 28, INK); pill(d, 80, 440, 'No evidence, no merge.', NAVY, 'white'); footer(d); save(im, 4)

# 5 Row of 11 zone tiles
im, d = canvas(); grad_bar(d, 0, 8)
T(d, (640, 120), 'ProofGate ZP-11', B, 88, NAVY, 'mm'); T(d, (640, 200), TAG, R, 28, MUTED, 'mm')
tw, gap = 82, 14; x0 = (W - (11 * tw + 10 * gap)) / 2
for i in range(11):
    x = x0 + i * (tw + gap); last = i == 10
    d.rounded_rectangle(P(x, 270, x + tw, 270 + tw), radius=16 * S, fill=GREEN if last else (234, 241, 255), outline=None if last else BLUE, width=2 * S)
    (tick(d, x + tw / 2, 270 + tw / 2, 2.4) if last else T(d, (x + tw / 2, 270 + tw / 2), str(i + 1), B, 34, BLUE, 'mm'))
pill(d, 640, 410, 'No evidence, no merge.', NAVY, 'white', anchor='c'); footer(d); save(im, 5)

# 6 Gate pillars motif
im, d = canvas((250, 251, 253))
for x in (900, 1120): d.rounded_rectangle(P(x, 150, x + 60, 470), radius=10 * S, fill=NAVY)
d.rounded_rectangle(P(880, 130, 1200, 170), radius=10 * S, fill=BLUE); shield(d, 1040, 330, 1.2, BLUE)
d.line(P(860, 470, 1220, 470), fill=LINE, width=4 * S)
T(d, (80, 110), 'THE ZERO-POINT STANDARD', SB, 20, BLUE); T(d, (80, 140), 'ProofGate', B, 92, NAVY); T(d, (80, 246), 'ZP-11', B, 92, BLUE)
T(d, (80, 380), 'Nothing ships without signed proof.', R, 30, INK); pill(d, 80, 440, 'No evidence, no merge.', NAVY, 'white'); footer(d); save(im, 6)

# 7 Warm paper, navy + gold seal
im, d = canvas((251, 248, 241)); d.rectangle(P(40, 40, W - 40, H - 40), outline=(220, 205, 170), width=2 * S)
cx, cy = 1040, 300
for r, c in ((130, GOLD), (118, (251, 248, 241)), (108, GOLD)): d.ellipse(P(cx - r, cy - r, cx + r, cy + r), fill=c)
T(d, (cx, cy - 20), 'ZP-11', B, 50, 'white', 'mm'); T(d, (cx, cy + 34), 'SIGNED · VERIFIED', SB, 15, 'white', 'mm')
T(d, (90, 110), 'ProofGate', B, 96, NAVY); T(d, (90, 222), 'ZP-11', B, 96, GOLD)
T(d, (90, 368), 'A fail-closed release gate with an', R, 28, INK); T(d, (90, 406), 'Ed25519-signed Proof-Pack.', R, 28, INK)
pill(d, 90, 462, 'No evidence, no merge.', NAVY, 'white')
T(d, (90, 568), 'Invented by Naquib Hatami', SB, 21, INK, 'lm'); T(d, (W - 90, 568), 'zp11.org · MIT License', SB, 21, GOLD, 'rm'); save(im, 7)

# 8 Green "pass" theme
im, d = canvas(); grad_bar(d, 0, 8, GREEN, (110, 220, 150))
T(d, (80, 92), 'RELEASE GATE · PASS / BLOCK', SB, 20, GREEN); T(d, (80, 122), 'ProofGate', B, 92, NAVY); T(d, (80, 228), 'ZP-11', B, 92, GREEN)
T(d, (80, 362), 'A fail-closed release gate with an', R, 30, INK); T(d, (80, 402), 'Ed25519-signed Proof-Pack.', R, 30, INK)
pill(d, 80, 464, 'No evidence, no merge.', GREEN, 'white'); ring(d, 1030, 320, 150, 18, GREEN, NAVY)
shield(d, 1030, 320, 1, GREEN); footer(d, acc=GREEN); save(im, 8)

# 9 Split with Proof-Pack card
im, d = canvas(); d.rectangle(P(780, 0, W, H), fill=(238, 244, 255))
d.rounded_rectangle(P(840, 120, 1220, 500), radius=20 * S, fill='white', outline=LINE, width=2 * S)
T(d, (870, 150), 'PROOF-PACK', SB, 18, BLUE)
for i, s in enumerate(['Zones 1–11 verified', 'Evidence hashes', 'Policy: fail-closed', 'Ed25519 signature']):
    y = 205 + i * 58; d.ellipse(P(870, y, 898, y + 28), fill=GREEN); tick(d, 884, y + 14, 0.9); T(d, (914, y + 14), s, SB, 22, INK, 'lm')
pill(d, 870, 440, 'MERGE ALLOWED', NAVY, 'white', 18)
T(d, (80, 110), 'THE ZERO-POINT STANDARD', SB, 20, BLUE); T(d, (80, 140), 'ProofGate', B, 88, NAVY); T(d, (80, 242), 'ZP-11', B, 88, BLUE)
T(d, (80, 378), 'Fail-closed release gate.', R, 30, INK); T(d, (80, 418), 'No evidence, no merge.', SB, 30, BLUE)
T(d, (80, 594), 'Invented by Naquib Hatami', SB, 21, INK, 'lm'); T(d, (740, 594), 'zp11.org · MIT', SB, 21, BLUE, 'rm'); save(im, 9)

# 10 Minimal typographic
im, d = canvas(); T(d, (640, 250), 'ProofGate ZP-11', B, 110, NAVY, 'mm')
d.rounded_rectangle(P(500, 330, 780, 338), radius=4 * S, fill=BLUE)
T(d, (640, 400), 'No evidence, no merge.', R, 36, MUTED, 'mm'); footer(d); save(im, 10)

# contact sheet
th = [Image.open(os.path.join(OUT, f'opt{i:02d}.png')).resize((560, 280), Image.LANCZOS) for i in range(1, 11)]
sheet = Image.new('RGB', (2 * 560 + 60, 5 * 330 + 20), (241, 245, 249)); sd = ImageDraw.Draw(sheet)
for i, t in enumerate(th):
    x, y = 20 + (i % 2) * 580, 20 + (i // 2) * 330
    sheet.paste(t, (x, y + 34)); sd.rectangle([x, y + 34, x + 559, y + 313], outline=(200, 208, 220), width=2)
    sd.text((x, y + 4), f'Option {i + 1}', font=ImageFont.truetype(os.path.join(F, B), 24), fill=NAVY)
sheet.save(os.path.join(OUT, 'ALL-OPTIONS.png'), optimize=True); print('done')
