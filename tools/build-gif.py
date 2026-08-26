# Turn a folder of PNG frames into a looping GIF.
#   python3 tools/build-gif.py <width> <colors> <out.gif> [fps] [framedir] [canvasWxH]
# canvasWxH pads the frames onto a fixed white canvas (e.g. 600x408) without
# distorting them - use it to match another asset's frame size.
from PIL import Image
import glob, sys

W      = int(sys.argv[1]) if len(sys.argv) > 1 else 900
COLORS = int(sys.argv[2]) if len(sys.argv) > 2 else 200
out    = sys.argv[3] if len(sys.argv) > 3 else "flow.gif"
FPS    = int(sys.argv[4]) if len(sys.argv) > 4 else 25
FRAMES = sys.argv[5] if len(sys.argv) > 5 else "/tmp/frames"
CANVAS = [int(v) for v in sys.argv[6].split("x")] if len(sys.argv) > 6 else None

def flat(path):
    im = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    return Image.alpha_composite(bg, im).convert("RGB")   # rounded corners -> white

files = sorted(glob.glob(FRAMES + "/*.png"))
src = [flat(f) for f in files]
aspect = src[0].width / src[0].height

if CANVAS:                        # fit inside the canvas, centred on white
    W, H = CANVAS
    fw = min(W, round(H * aspect))
    fh = round(fw / aspect)
    ox, oy = (W - fw) // 2, (H - fh) // 2
    frames = []
    for im in src:
        page = Image.new("RGB", (W, H), (255, 255, 255))
        page.paste(im.resize((fw, fh), Image.LANCZOS), (ox, oy))
        frames.append(page)
else:
    H = round(W / aspect)
    frames = [im.resize((W, H), Image.LANCZOS) for im in src]

# one global palette, sampled across the whole loop, so colours never shift between frames
picks = [round(len(frames) * k / 5) for k in range(5)]
sample = Image.new("RGB", (W, H * len(picks)))
for k, i in enumerate(picks):
    sample.paste(frames[i], (0, H * k))
pal = sample.quantize(colors=COLORS, method=Image.MEDIANCUT)

q = [f.quantize(palette=pal, dither=Image.NONE) for f in frames]
q[0].save(out, save_all=True, append_images=q[1:], loop=0, duration=round(1000 / FPS),
          optimize=True, disposal=1)
print(out, W, "x", H, COLORS, "colors", FPS, "fps", len(frames), "frames")
