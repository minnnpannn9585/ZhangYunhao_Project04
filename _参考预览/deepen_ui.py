from pathlib import Path
from PIL import Image

roots = [
    Path(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard"),
    Path(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Dialogue"),
]

def deepen(path):
    im = Image.open(path).convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 12:
                px[x, y] = (0, 0, 0, 0)
                continue
            if b > r + 12 and b > g:
                nr, ng, nb = int(r * 0.5), int(g * 0.55), int(min(255, b * 0.78))
            else:
                nr = ng = nb = int(((r + g + b) / 3) * 0.36)
            na = min(255, int(a * 1.15 + 90))
            px[x, y] = (nr, ng, nb, na)
    im.save(path)

count = 0
for root in roots:
    for path in root.rglob("*.png"):
        deepen(path)
        count += 1
print("deepened", count)
