# Dessine les icônes PNG de l'appli (le « 7 » jaune et bleu nuit), sans police.
import sys
from PIL import Image, ImageDraw
out = sys.argv[1] if len(sys.argv) > 1 else '.'
P = [(46, 0), (470, 0), (1251, 1166), (1305, 1490), (199, 1490), (143, 1152), (821, 1152)]
def icon(size, h, name):
    S = size * 4
    im = Image.new('RGB', (S, S), '#ffcb45')
    k = h * S / 1490
    pts = [(S / 2 + (x - 675.5) * k, S / 2 - (y - 745) * k) for x, y in P]
    ImageDraw.Draw(im).polygon(pts, fill='#101b30')
    im.resize((size, size), Image.LANCZOS).save(f'{out}/{name}')
icon(180, 0.57, 'apple-touch-icon.png')
icon(192, 0.57, 'icon-192.png')
icon(512, 0.57, 'icon-512.png')
icon(512, 0.41, 'icon-maskable-512.png')
