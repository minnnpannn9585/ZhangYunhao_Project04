from collections import deque
from pathlib import Path
from PIL import Image

src = Path(r"E:\ZhangYunhao_Project04\_参考预览\1795331678398.png")
im = Image.open(src).convert("RGB")
w, h = im.size
pix = im.load()
step = 3
sw, sh = w // step, h // step
ink = [[False] * sw for _ in range(sh)]
for y in range(sh):
    for x in range(sw):
        r, g, b = pix[x * step, y * step]
        if max(r, g, b) < 200 or (b > r + 18 and b > g + 8 and max(r, g, b) < 250):
            ink[y][x] = True

vis = [[False] * sw for _ in range(sh)]
boxes = []
for y in range(sh):
    for x in range(sw):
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
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = cy + dy, cx + dx
                    if ny < 0 or nx < 0 or ny >= sh or nx >= sw:
                        continue
                    if vis[ny][nx] or not ink[ny][nx]:
                        continue
                    vis[ny][nx] = True
                    q.append((ny, nx))
        if count < 12:
            continue
        boxes.append((count, minx * step, miny * step, (maxx + 1) * step, (maxy + 1) * step))

boxes.sort(key=lambda b: (b[2] // 80, b[1]))
for b in boxes:
    print(b)
print("count", len(boxes))
