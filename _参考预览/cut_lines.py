from pathlib import Path
from PIL import Image

src_dir = Path(r"E:\ZhangYunhao_Project04\_参考预览\手写句子")
out = Path(r"E:\ZhangYunhao_Project04\_参考预览\手写句子\切")
out.mkdir(parents=True, exist_ok=True)

def is_ink(r, g, b):
    return min(r, g, b) < 200

def mask_rows(im, x0, x1):
    px = im.load()
    h = im.size[1]
    rows = []
    for y in range(h):
        hit = 0
        for x in range(x0, x1, 2):
            if is_ink(*px[x, y]):
                hit += 1
        rows.append(hit > 3)
    return rows

def spans(flags, gap_limit):
    found = []
    start = None
    gap = 0
    for i, on in enumerate(flags):
        if on:
            if start is None:
                start = i
            gap = 0
        elif start is not None:
            gap += 1
            if gap > gap_limit:
                found.append((start, i - gap))
                start = None
    if start is not None:
        found.append((start, len(flags) - 1))
    return [(a, b) for a, b in found if b - a > 12]

def trim(im, box, pad=14):
    w, h = im.size
    x0 = max(0, min(w - 1, box[0]))
    y0 = max(0, min(h - 1, box[1]))
    x1 = max(0, min(w - 1, box[2]))
    y1 = max(0, min(h - 1, box[3]))
    px = im.load()
    minx, miny, maxx, maxy = x1, y1, x0, y0
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if not is_ink(*px[x, y]):
                continue
            if x < minx:
                minx = x
            if x > maxx:
                maxx = x
            if y < miny:
                miny = y
            if y > maxy:
                maxy = y
    if maxx <= minx:
        return None
    return (
        max(0, minx - pad),
        max(0, miny - pad),
        min(w, maxx + pad + 1),
        min(h, maxy + pad + 1),
    )

def x_gap(im, box, min_gap=70):
    x0, y0, x1, y1 = box
    px = im.load()
    empty = 0
    best = None
    run = None
    for x in range(x0, x1):
        hit = 0
        for y in range(y0, y1, 2):
            if is_ink(*px[x, y]):
                hit += 1
                break
        if hit == 0:
            if run is None:
                run = x
            empty += 1
        else:
            if run is not None and x - run >= min_gap:
                if best is None or x - run > best[1] - best[0]:
                    best = (run, x)
            run = None
    return best

pages = {
    "1795406493956": [(0, 640), (640, 2000)],
}

count = 0
for path in sorted(src_dir.glob("1795*.png")):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    columns = pages.get(path.stem, [(0, w)])
    n = 0
    for ci, (cx0, cx1) in enumerate(columns):
        for a, b in spans(mask_rows(im, cx0, cx1), 18):
            box = (cx0, a, cx1, b)
            gap = x_gap(im, box) if (cx1 - cx0) > 1200 else None
            parts = [box]
            if gap:
                parts = [(cx0, a, gap[0], b), (gap[1], a, cx1, b)]
            for part in parts:
                tight = trim(im, part)
                if tight is None:
                    continue
                crop = im.crop(tight)
                if crop.size[0] < 30 or crop.size[1] < 18:
                    continue
                dest = out / f"{path.stem}_{n:02d}.png"
                crop.save(dest)
                print(dest.name, crop.size)
                n += 1
                count += 1
print("total", count)
