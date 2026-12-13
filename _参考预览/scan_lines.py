from pathlib import Path
from PIL import Image

folder = Path(r"E:\ZhangYunhao_Project04\_参考预览\手写句子")

def ink(px, x, y):
    r, g, b = px[x, y]
    return min(r, g, b) < 210 or (b > r + 8 and b < 230)

for path in sorted(folder.glob("1795*.png")):
    im = path.convert("RGB") if False else Image.open(path).convert("RGB")
    px = im.load()
    w, h = im.size
    rows = []
    for y in range(h):
        hit = 0
        for x in range(0, w, 3):
            if ink(px, x, y):
                hit += 1
        rows.append(hit > 4)
    spans = []
    start = None
    gap = 0
    for y, on in enumerate(rows):
        if on:
            if start is None:
                start = y
            gap = 0
        elif start is not None:
            gap += 1
            if gap > 28:
                spans.append((start, y - gap))
                start = None
    if start is not None:
        spans.append((start, h - 1))
    print("\n", path.name, im.size)
    for a, b in spans:
        minx, maxx = w, 0
        for y in range(a, b + 1, 2):
            for x in range(0, w, 2):
                if not ink(px, x, y):
                    continue
                if x < minx:
                    minx = x
                if x > maxx:
                    maxx = x
        print(f"  y {a:4}-{b:4} x {minx:4}-{maxx:4} h {b-a}")
