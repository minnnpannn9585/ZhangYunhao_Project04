from PIL import Image

im = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\1795403734216.png").convert("RGBA")
w, h = im.size
px = im.load()
step = 3
cols = w // step
rows = h // step
grid = [[False] * cols for _ in range(rows)]
for y in range(rows):
    for x in range(cols):
        r, g, b, a = px[x * step, y * step]
        if a > 20 and not (r > 245 and g > 245 and b > 245):
            grid[y][x] = True

seen = [[False] * cols for _ in range(rows)]
blobs = []
for y in range(rows):
    for x in range(cols):
        if not grid[y][x] or seen[y][x]:
            continue
        stack = [(x, y)]
        seen[y][x] = True
        minx = maxx = x
        miny = maxy = y
        count = 0
        blue = 0
        while stack:
            cx, cy = stack.pop()
            count += 1
            r, g, b, a = px[cx * step, cy * step]
            if b > r + 30 and b > g + 15:
                blue += 1
            minx = min(minx, cx)
            maxx = max(maxx, cx)
            miny = min(miny, cy)
            maxy = max(maxy, cy)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = cx + dx, cy + dy
                if 0 <= nx < cols and 0 <= ny < rows and grid[ny][nx] and not seen[ny][nx]:
                    seen[ny][nx] = True
                    stack.append((nx, ny))
        if count < 8:
            continue
        blobs.append((count, minx * step, miny * step, maxx * step, maxy * step, blue))

blobs.sort(key=lambda item: (item[2], item[1]))
for blob in blobs:
    print(blob)
