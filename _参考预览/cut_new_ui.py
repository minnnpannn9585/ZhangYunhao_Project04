from pathlib import Path
from PIL import Image

src = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\1795403734216.png").convert("RGBA")

def crop(box):
    return src.crop(box)

def trim(im, pad=16):
    px = im.load()
    w, h = im.size
    minx, miny, maxx, maxy = w, h, 0, 0
    found = False
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 10 or (r > 246 and g > 246 and b > 246):
                continue
            found = True
            minx = min(minx, x)
            miny = min(miny, y)
            maxx = max(maxx, x)
            maxy = max(maxy, y)
    if not found:
        return im
    return im.crop((max(0, minx - pad), max(0, miny - pad), min(w, maxx + 1 + pad), min(h, maxy + 1 + pad)))

def ink(im):
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 10 or (r > 236 and g > 236 and b > 236):
                px[x, y] = (0, 0, 0, 0)
                continue
            shade = 255 - min(r, g, b)
            alpha = min(255, int(shade * 3.4))
            if alpha < 22:
                px[x, y] = (0, 0, 0, 0)
                continue
            if b > r + 18 and b > 70:
                px[x, y] = (28, 72, 176, alpha)
            else:
                px[x, y] = (42, 38, 34, alpha)
    return im

pieces = {
    "Jump": (140, 120, 310, 240),
    "Square": (540, 100, 740, 240),
    "Tab": (820, 70, 1400, 270),
    "Space": (800, 250, 1400, 500),
    "Sleep": (280, 490, 1850, 700),
}
preview = Path(r"E:\ZhangYunhao_Project04\_参考预览\新UI")
game = Path(r"E:\ZhangYunhao_Project04\Assets\Game\Resources")
targets = {
    "Jump": game / "Keyboard" / "Jump.png",
    "Square": game / "Keyboard" / "Square.png",
    "Tab": game / "Keyboard" / "Letters" / "Tab.png",
    "Space": game / "Keyboard" / "Letters" / "Space.png",
    "Sleep": game / "Dialogue" / "Sleep.png",
}
for name, box in pieces.items():
    done = ink(trim(crop(box)))
    done.save(preview / (name + ".png"))
    targets[name].parent.mkdir(parents=True, exist_ok=True)
    done.save(targets[name])
    print(name, done.size)
