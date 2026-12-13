from PIL import Image

im = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\1795403734216.png").convert("RGBA")
w, h = im.size
px = im.load()
ink = []
for y in range(0, h, 2):
    for x in range(0, w, 2):
        r, g, b, a = px[x, y]
        if a < 20:
            continue
        if r > 245 and g > 245 and b > 245:
            continue
        ink.append((x, y, r, g, b))
print("samples", len(ink))
if not ink:
    raise SystemExit
xs = [p[0] for p in ink]
ys = [p[1] for p in ink]
print("bounds", min(xs), min(ys), max(xs), max(ys))
# rough rows
bands = {}
for x, y, r, g, b in ink:
    key = y // 80
    bands.setdefault(key, [x, x, y, y, 0])
    band = bands[key]
    band[0] = min(band[0], x)
    band[1] = max(band[1], x)
    band[2] = min(band[2], y)
    band[3] = max(band[3], y)
    band[4] += 1
for key in sorted(bands):
    print(key, bands[key])
