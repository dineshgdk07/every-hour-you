"""Makes the printable QR card with the full secret link, on this computer only.
Usage: python3 tools/make_qr.py private https://dineshgdk07.github.io/every-hour-you/
Needs: pip install segno pillow. Writes private/qr-card.png and private/link.txt."""
import io, sys, segno
from PIL import Image, ImageDraw, ImageFont
d = sys.argv[1] if len(sys.argv) > 1 else 'private'
base = sys.argv[2] if len(sys.argv) > 2 else 'https://dineshgdk07.github.io/every-hour-you/'
key = open(f'{d}/key.txt').read().strip()
link = base.rstrip('/') + '/#' + key
open(f'{d}/link.txt', 'w').write(link + '\n')
buf = io.BytesIO(); segno.make(link, error='q', micro=False).save(buf, kind='png', scale=14, border=2, dark='#2b2620', light='#fbf6ea')
qr = Image.open(io.BytesIO(buf.getvalue())).convert('RGB')
W, H = 1240, 1748  # A6 at 300 dpi
card = Image.new('RGB', (W, H), '#f3ead6'); g = ImageDraw.Draw(card)
cx, cy, r = W // 2, 700, 470
g.ellipse((cx - r, cy - r, cx + r, cy + r), fill='#fbf6ea', outline='#b98d50', width=26)
g.ellipse((cx - r + 30, cy - r + 30, cx + r - 30, cy + r - 30), outline='#7d5b2f', width=3)
g.rectangle((cx + r + 4, cy - 40, cx + r + 40, cy + 40), fill='#b98d50')
side = int(r * 1.22); qr = qr.resize((side, side), Image.NEAREST)
card.paste(qr, (cx - side // 2, cy - side // 2))
try: font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 74)
except OSError: font = ImageFont.load_default()
for i, line in enumerate(['Do you have', 'a little time?']):
    w = g.textlength(line, font=font); g.text((cx - w / 2, 1300 + i * 100), line, fill='#2b2620', font=font)
card.save(f'{d}/qr-card.png', dpi=(300, 300))
print('wrote', f'{d}/qr-card.png')
