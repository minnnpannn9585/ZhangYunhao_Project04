from pathlib import Path
from PIL import Image

folder = Path(r"E:\ZhangYunhao_Project04\_参考预览\手写句子\切")

def is_ink(r, g, b):
    return min(r, g, b) < 200

def split(path):
    im = Image.open(path).convert("RGB")
    px = im.load()
    w, h = im.size
    if h < 170:
        return
    gaps = []
    run = None
    for y in range(h):
        hit = 0
        for x in range(0, w, 2):
            if is_ink(*px[x, y]):
                hit += 1
        if hit < 2:
            if run is None:
                run = y
        else:
            if run is not None and y - run >= 8:
                gaps.append((run, y))
            run = None
    if not gaps:
        print(path.name, "no gap")
        return
    gaps.sort(key=lambda g: g[1] - g[0], reverse=True)
    a, b = gaps[0]
    print(path.name, "split", a, b, "h", h)
    im.crop((0, 0, w, a)).save(folder / (path.stem + "a.png"))
    im.crop((0, b, w, h)).save(folder / (path.stem + "b.png"))

for name in [
    "1795406060871_04", "1795406060871_06",
    "1795406305128_01", "1795406305128_02", "1795406305128_04",
    "1795406414760_01",
    "1795407980671_00", "1795407980671_03",
    "1795408105990_05", "1795408105990_06",
]:
    split(folder / (name + ".png"))
