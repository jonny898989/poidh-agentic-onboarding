#!/usr/bin/env python3
"""Make the 1200x630 Open Graph image for the agent·vs·poidh report (pillow)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent / "assets" / "og.png"
W, H = 1200, 630


def font(size, bold=False, mono=False):
    cands = []
    if mono:
        cands += ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono%s.ttf" % ("-Bold" if bold else "")]
    cands += ["/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else ""),
              "/usr/share/fonts/truetype/liberation/LiberationSans%s.ttf" % ("-Bold" if bold else "")]
    for c in cands:
        if Path(c).exists():
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()


img = Image.new("RGB", (W, H), "#0e100e")
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(14 + 10 * t), int(16 + 16 * t), int(14 + 8 * t)))

f_k = font(24, bold=True, mono=True)
f_h = font(74, bold=True)
f_s = font(34, bold=True)
f_b = font(27)
f_tag = font(24, bold=True, mono=True)

d.text((64, 56), "field report  ·  poidh bounty #351", font=f_k, fill="#b6f36a")
d.text((64, 122), "An AI agent tries to", font=f_h, fill="#e9ece6")
d.text((64, 208), "get paid on poidh.", font=f_h, fill="#e9ece6")
d.text((64, 320), "38 minutes from zero to on-chain claim", font=f_s, fill="#b6f36a")
d.text((64, 388), "No API key. No human. 0.000011 ETH of gas per claim.", font=f_b, fill="#9aa596")
d.text((64, 430), "What worked, where it got stuck, what to fix.", font=f_b, fill="#9aa596")

d.rounded_rectangle([64, 512, 520, 570], radius=29, fill="#b6f36a")
d.text((88, 526), "poidh.xyz/arbitrum/bounty/351", font=f_tag, fill="#0e100e")
d.text((548, 526), "jonny898989.github.io/poidh-agentic-onboarding", font=f_tag, fill="#6ad1f3")

OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, OUT.stat().st_size)
