from pathlib import Path
from PIL import Image

folder = Path(r"E:\ZhangYunhao_Project04\_参考预览\手写句子\切")

def cuts(im):
    px = im.load()
    w, h = im.size
    hits = []
    for y in range(h):
        hit = 0
        for x in range(0, w, 2):
            r, g, b = px[x, y]
            if min(r, g, b) < 190:
                hit += 1
        hits.append(hit)
    peak = max(hits) or 1
    ys = []
    for y in range(12, h - 12):
        if hits[y] > peak * 0.18:
            continue
        if hits[y] <= hits[y - 1] and hits[y] <= hits[y + 1]:
            if not ys or y - ys[-1] > 28:
                ys.append(y)
    return ys

for name in [
    "1795406060871_04", "1795406060871_06",
    "1795406305128_01", "1795406305128_04",
    "1795406414760_01",
    "1795407980671_00", "1795407980671_03",
    "1795408105990_06",
]:
    im = Image.open(folder / (name + ".png"))
    print(name, im.size[1], cuts(im))
