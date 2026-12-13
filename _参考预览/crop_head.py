import subprocess
from pathlib import Path
from PIL import Image

ffmpeg = r"C:\Program Files\BlueStacks_nxt\ffmpeg.exe"
src = r"C:\Users\s't'q\Downloads\VID_20261121_152052.mp4"
out = Path(r"E:\ZhangYunhao_Project04\_参考预览\头部视频")
frame = out / "full.jpg"
subprocess.run(
    [ffmpeg, "-y", "-hide_banner", "-ss", "1.2", "-i", src, "-frames:v", "1", str(frame)],
    check=True,
)
im = Image.open(frame).convert("RGB")
px = im.load()
w, h = im.size
print("size", w, h)
# orange blob
pts = []
for y in range(0, h, 2):
    for x in range(0, w, 2):
        r, g, b = px[x, y]
        if r > 180 and g > 70 and g < 190 and b < 90 and r > g + 40:
            pts.append((x, y, r, g, b))
print("orange", len(pts))
if not pts:
    raise SystemExit("no orange")
xs = [p[0] for p in pts]
ys = [p[1] for p in pts]
box = (min(xs) - 20, min(ys) - 20, max(xs) + 20, max(ys) + 20)
print("box", box)
crop = im.crop(box)
crop.save(out / "head.jpg")
rs = sorted(p[2] for p in pts)
gs = sorted(p[3] for p in pts)
bs = sorted(p[4] for p in pts)
n = len(pts)
print("median", rs[n // 2], gs[n // 2], bs[n // 2])
print("bright", rs[int(n * 0.9)], gs[int(n * 0.9)], bs[int(n * 0.9)])
