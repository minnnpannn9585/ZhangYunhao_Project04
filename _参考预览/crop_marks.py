from collections import deque
from pathlib import Path
from PIL import Image

im = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\键盘切片\marks.png").convert("RGB")
w, h = im.size
pix = im.load()
ink = [[False] * w for _ in range(h)]
for y in range(h):
    row = ink[y]
    for x in range(w):
        r, g, b = pix[x, y]
        if b > r + 12 and b > g + 6 and max(r, g, b) < 245:
            row[x] = True
vis = [[False] * w for _ in range(h)]
boxes = []
for y in range(0, h, 2):
    for x in range(0, w, 2):
        if not ink[y][x] or vis[y][x]:
            continue
        q = deque([(y, x)])
        vis[y][x] = True
        minx = maxx = x
        miny = maxy = y
        count = 0
        while q:
            cy, cx = q.popleft()
            count += 1
            if cx < minx: minx = cx
            if cx > maxx: maxx = cx
            if cy < miny: miny = cy
            if cy > maxy: maxy = cy
            for ny in (cy - 2, cy, cy + 2):
                for nx in (cx - 2, cx, cx + 2):
                    if ny < 0 or nx < 0 or ny >= h or nx >= w:
                        continue
                    if vis[ny][nx] or not ink[ny][nx]:
                        continue
                    vis[ny][nx] = True
                    q.append((ny, nx))
        if count < 20:
            continue
        boxes.append((count, minx, miny, maxx, maxy))
boxes.sort(key=lambda b: (b[2], b[1]))
out = Path(r"E:\ZhangYunhao_Project04\_参考预览\键盘切片")
for i, b in enumerate(boxes):
    print(i, b)
    pad = 8
    box = (max(0, b[1] - pad), max(0, b[2] - pad), min(w, b[3] + pad), min(h, b[4] + pad))
    im.crop(box).save(out / f"mark_{i}.png")
