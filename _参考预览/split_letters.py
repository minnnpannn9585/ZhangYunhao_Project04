from collections import deque
from pathlib import Path
from PIL import Image

im = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\1795331678398.png").convert("RGB")
# letter band from the earlier scan
crop = im.crop((140, 520, 1950, 1100))
crop.save(r"E:\ZhangYunhao_Project04\_参考预览\字母带.png")
w, h = crop.size
pix = crop.load()
ink = [[False] * w for _ in range(h)]
for y in range(h):
    for x in range(w):
        r, g, b = pix[x, y]
        if max(r, g, b) < 185:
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
            for ny in range(cy - 3, cy + 4):
                for nx in range(cx - 3, cx + 4):
                    if ny < 0 or nx < 0 or ny >= h or nx >= w:
                        continue
                    if vis[ny][nx] or not ink[ny][nx]:
                        continue
                    vis[ny][nx] = True
                    q.append((ny, nx))
        if count < 25:
            continue
        boxes.append((count, minx, miny, maxx, maxy))
boxes.sort(key=lambda b: (b[2] // 90, b[1]))
out = Path(r"E:\ZhangYunhao_Project04\_参考预览\字母")
out.mkdir(exist_ok=True)
print("letters", len(boxes))
for i, b in enumerate(boxes):
    print(i, b)
    pad = 6
    crop.crop((max(0, b[1] - pad), max(0, b[2] - pad), min(w, b[3] + pad), min(h, b[4] + pad))).save(out / f"{i:02d}.png")
