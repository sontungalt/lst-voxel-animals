# Labels showreel frames, then builds <Name>_showreel.mp4 (30 fps), a 15 fps GIF and a views + jaw still sheet.
# Run: python3 showreel_pack.py <showreel_dir> "<Animal name>"
import glob, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

D = sys.argv[1]; TITLE = sys.argv[2] if len(sys.argv) > 2 else 'Animal'
L = os.path.join(D, 'labelled'); os.makedirs(L, exist_ok=True)
try: FONT = ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf', 30)
except OSError: FONT = ImageFont.load_default()
SECTIONS = [('turn', 'TURNAROUND  (Idle)'), ('walk_side', 'WALK  side'), ('walk_34', 'WALK  3/4'),
            ('jaw_34', 'JAW OPEN / CLOSE  3/4'), ('jaw_side', 'JAW OPEN / CLOSE  side')]
n = 0
for sec, label in SECTIONS:
    for f in sorted(glob.glob(os.path.join(D, sec, '*.png'))):
        im = Image.open(f).convert('RGB'); d = ImageDraw.Draw(im)
        d.text((24, 20), TITLE.upper() + '  rigged', font=FONT, fill=(150, 150, 155))
        d.text((24, 58), label, font=FONT, fill=(255, 255, 255))
        im.save(os.path.join(L, '%05d.png' % n)); n += 1
slug = re.sub(r'\W+', '', TITLE) or 'Animal'
mp4 = os.path.join(D, slug + '_showreel.mp4'); gif = os.path.join(D, slug + '_showreel.gif')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', os.path.join(L, '%05d.png'),
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', mp4], check=True)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mp4, '-vf',
                'fps=15,scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse', gif], check=True)

# still sheet: turntable az = frame * 3 (0 front, 45 = 3/4 rear on its right, 90 side, 180 back), + jaw shut / wide
picks = [('turn', 0, 'front'), ('turn', 15, '3/4 front'), ('turn', 30, 'side'), ('turn', 60, 'back'), ('turn', 45, '3/4 rear'),
         ('jaw_side', 0, 'jaw shut'), ('jaw_side', 13, 'jaw wide'), ('jaw_34', 13, 'jaw wide 3/4')]
picks = [p for p in picks if os.path.exists(os.path.join(D, p[0], '%04d.png' % p[1]))]
W, H = 480, 360; cols = 4; rows = (len(picks) + cols - 1) // cols
sheet = Image.new('RGB', (W * cols, H * rows), (51, 51, 53)); d = ImageDraw.Draw(sheet)
for i, (sec, fr, lab) in enumerate(picks):
    im = Image.open(os.path.join(D, sec, '%04d.png' % fr)).convert('RGB').resize((W, H), Image.LANCZOS)
    x, y = (i % cols) * W, (i // cols) * H; sheet.paste(im, (x, y)); d.text((x + 12, y + 10), lab, font=FONT, fill='white')
sheet.save(os.path.join(D, slug + '_views_sheet.png'))
print('PACK_OK', n, 'frames ->', mp4)
