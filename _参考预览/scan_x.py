from pathlib import Path
from PIL import Image

def ink_at(px, x, y):
    r, g, b = px[x, y]
    return min(r, g, b) < 205

for name in ["1795406060871", "1795406493956", "1795408105990"]:
    im = Image.open(rf"E:\ZhangYunhao_Project04\_参考预览\手写句子\{name}.png").convert("RGB")
    px = im.load()
    w, h = im.size
    cols = []
    for x in range(w):
        hit = 0
        for y in range(0, h, 4):
            if ink_at(px, x, y):
                hit += 1
        cols.append(hit)
    # print runs of empty columns
    empty = []
    start = None
    for x, hit in enumerate(cols):
        if hit < 2:
            if start is None:
                start = x
        elif start is not None:
            if x - start > 40:
                empty.append((start, x, x - start))
            start = None
    print(name, "gaps", empty[:12])
