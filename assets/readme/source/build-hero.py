"""Rebuild the README cover from its SVG layout and repository photos (Pillow)."""
from pathlib import Path
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[3]
SOURCE = Path(__file__).resolve().parent
SCALE = 2
BG = '#111923'
FONT_DIR = Path('C:/Windows/Fonts')
# The editable SVG defines all copy and text coordinates; this renderer uses Windows fonts.
ns = {'s': 'http://www.w3.org/2000/svg'}
layout = ET.parse(SOURCE / 'hero-layout.svg').getroot()
subject = Image.new('RGBA', (580 * SCALE, 560 * SCALE))
photos = [
    ('美景/微信图片_2026-05-02_160753_426.jpg', 18, 50, 166, 263),
    ('动物/cat.jpg', 18, 327, 166, 186),
    ('美景/微信图片_2026-05-02_160917_038.jpg', 198, 24, 166, 193),
    ('美景/微信图片_2026-05-02_161015_678.jpg', 198, 231, 166, 276),
    ('动物/coffee-cat.jpg', 378, 66, 166, 268),
    ('动物/food-cat.jpg', 378, 348, 166, 180),
]
for name, x, y, w, h in photos:
    with Image.open(ROOT / 'public/albums' / name) as image:
        tile = ImageOps.fit(ImageOps.exif_transpose(image).convert('RGB'), (w*SCALE, h*SCALE))
    mask = Image.new('L', tile.size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, tile.width-1, tile.height-1), radius=10*SCALE, fill=255)
    subject.paste(tile, (x*SCALE, y*SCALE), mask)
assert all(subject.getpixel(p)[3] == 0 for p in [(0, 0), (1159, 0), (0, 1119), (1159, 1119)])
subject.save(SOURCE / 'hero-subject.png', optimize=True)
canvas = Image.new('RGB', (1200*SCALE, 560*SCALE), BG)
draw = ImageDraw.Draw(canvas)
draw.line([(56*SCALE,101*SCALE),(56*SCALE,62*SCALE),(81*SCALE,62*SCALE),(90*SCALE,71*SCALE),(122*SCALE,71*SCALE),(122*SCALE,101*SCALE),(56*SCALE,101*SCALE)], fill='#9cc8e7', width=2*SCALE)
draw.line((58*SCALE,337*SCALE,126*SCALE,337*SCALE), fill='#9cc8e7', width=3*SCALE)
for text in layout.findall('.//s:text', ns):
    value = text.text
    chinese = any(ord(c) > 127 and c not in '→' for c in value)
    name = 'msyh.ttc' if chinese else ('segoeuib.ttf' if text.get('font-weight') == '700' else 'segoeui.ttf')
    font = ImageFont.truetype(str(FONT_DIR / name), round(float(text.get('font-size'))*SCALE))
    x, y = float(text.get('x'))*SCALE, float(text.get('y'))*SCALE
    spacing = float(text.get('letter-spacing', '0'))*SCALE
    if spacing:
        for char in value:
            draw.text((x,y), char, font=font, fill=text.get('fill'), anchor='ls')
            x += draw.textlength(char, font=font) + spacing
    else:
        draw.text((x,y), value, font=font, fill=text.get('fill'), anchor='ls')
canvas.paste(subject, (620*SCALE, 0), subject)
canvas.save(ROOT / 'assets/readme/hero.png', optimize=True)
print('Built hero.png (2400 x 1120) and transparent hero-subject.png from six repository images.')
