from PIL import Image
import glob, sys

W = int(sys.argv[1]) if len(sys.argv) > 1 else 900
COLORS = int(sys.argv[2]) if len(sys.argv) > 2 else 200
out = sys.argv[3] if len(sys.argv) > 3 else "/tmp/flow.gif"

files = sorted(glob.glob("/tmp/frames/*.png"))
def flat(path):
    im = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    return Image.alpha_composite(bg, im).convert("RGB")   # rounded corners -> white

src = [flat(f) for f in files]
H = round(W * src[0].height / src[0].width)
frames = [im.resize((W, H), Image.LANCZOS) for im in src]

# one global palette, sampled across the whole loop, so colours never shift between frames
sample = Image.new("RGB", (W, H * 5))
for k, i in enumerate([0, 20, 45, 62, 78]):
    sample.paste(frames[i], (0, H * k))
pal = sample.quantize(colors=COLORS, method=Image.MEDIANCUT)

q = [f.quantize(palette=pal, dither=Image.NONE) for f in frames]
q[0].save(out, save_all=True, append_images=q[1:], loop=0, duration=40,
          optimize=True, disposal=1)
print(out, W, "x", H, COLORS, "colors")
