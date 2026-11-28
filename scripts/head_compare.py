# Builds a labelled sheet from head_check.py output: one dir = one row set, two dirs = BEFORE / AFTER rows.
# Run: python3 head_compare.py <dir> [<after_dir>] <out.png>
import glob, os, sys
from PIL import Image, ImageDraw, ImageFont

*dirs, out = sys.argv[1:]
try: F = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 22)
except OSError: F = ImageFont.load_default()
names = [os.path.basename(p)[:-4] for p in sorted(glob.glob(os.path.join(dirs[0], '*.png')))]
EYES = ['eye_front', 'eye_high34', 'eye_34', 'eye_side']
deg = lambda n: float(n.rsplit('_', 1)[1])
groups = [[n for n in EYES if n in names], sorted([n for n in names if n.startswith('jaw_side')], key=deg), sorted([n for n in names if n.startswith('jaw_34')], key=deg)]
groups = [g for g in groups if g]
if not groups: sys.exit('no head_check renders in %s: run head_check.py first' % dirs[0])
W, H = 480, 360; cols = max(len(g) for g in groups); rows = len(groups) * len(dirs)
s = Image.new('RGB', (W * cols, H * rows), (40, 40, 40)); d = ImageDraw.Draw(s); r = 0
for g in groups:
    for k, dd in enumerate(dirs):
        tag = ('BEFORE  ', 'AFTER  ')[k] if len(dirs) == 2 else ''
        for c, n in enumerate(g):
            p = os.path.join(dd, n + '.png')
            if os.path.exists(p): s.paste(Image.open(p).convert('RGB').resize((W, H)), (c * W, r * H))
            d.text((c * W + 8, r * H + 6), tag + n.replace('_', ' '), font=F, fill='white')
        r += 1
s.save(out); print('SHEET_OK', out)
