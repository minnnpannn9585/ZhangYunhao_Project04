from collections import deque
from pathlib import Path
from PIL import Image

im = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\1795333801657.png").convert("RGB")
w, h = im.size
pix = im.load()
ink = [[False] * w for _ in range(h)]
for y in range(0, h, 2):
    for x in range(0, w, 2):
        r, g, b = pix[x, y]
        if max(r, g, b) < 210:
            ink[y][x] = True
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
            minx = min(minx, cx); maxx = max(maxx, cx)
            miny = min(miny, cy); maxy = max(maxy, cy)
            for ny in (cy - 2, cy, cy + 2):
                for nx in (cx - 2, cx, cx + 2):
                    if ny < 0 or nx < 0 or ny >= h or nx >= w:
                        continue
                    if vis[ny][nx] or not ink[ny][nx]:
                        continue
                    vis[ny][nx] = True
                    q.append((ny, nx))
        if count < 30:
            continue
        boxes.append((count, minx, miny, maxx, maxy))
boxes.sort(key=lambda b: (b[2], b[1]))
out = Path(r"E:\ZhangYunhao_Project04\_参考预览\新图切片")
out.mkdir(exist_ok=True)
for i, b in enumerate(boxes):
    print(i, b)
    pad = 12
    im.crop((max(0, b[1] - pad), max(0, b[2] - pad), min(w, b[3] + pad), min(h, b[4] + pad))).save(out / f"{i}.png")
