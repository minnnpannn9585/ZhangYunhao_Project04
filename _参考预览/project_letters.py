from PIL import Image, ImageDraw

im = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\字母带.png").convert("RGB")
w, h = im.size
pix = im.load()
print("size", w, h)

def ink_at(x, y):
    r, g, b = pix[x, y]
    return max(r, g, b) < 190

# three bands by looking at y histogram
hist = [0] * h
for y in range(h):
    hist[y] = sum(1 for x in range(w) if ink_at(x, y))
# print bands of ink
on = False
for y, n in enumerate(hist):
    if n > 8 and not on:
        start = y
        on = True
    elif n <= 8 and on:
        print("row", start, y, "count", sum(hist[start:y]))
        on = False
if on:
    print("row", start, h)

bands = [(30, 210), (210, 400), (400, 570)]
out = r"E:\ZhangYunhao_Project04\_参考预览\字母"
for bi, (y0, y1) in enumerate(bands):
    col = [0] * w
    for x in range(w):
        col[x] = sum(1 for y in range(y0, y1) if ink_at(x, y))
    spans = []
    on = False
    for x, n in enumerate(col):
        if n > 2 and not on:
            a = x
            on = True
        elif n <= 2 and on:
            if x - a > 12:
                spans.append((a, x, sum(col[a:x])))
            on = False
    if on and w - a > 12:
        spans.append((a, w, sum(col[a:w])))
    # merge spans separated by a small gap
    merged = []
    for s in spans:
        if merged and s[0] - merged[-1][1] < 18:
            prev = merged[-1]
            merged[-1] = (prev[0], s[1], prev[2] + s[2])
        else:
            merged.append(s)
    print("band", bi, merged)
    strip = im.crop((0, y0, w, y1))
    draw = ImageDraw.Draw(strip)
    for i, (a, b, _c) in enumerate(merged):
        draw.rectangle((a, 0, b, 8), fill=(200, 0, 0))
        glyph = im.crop((max(0, a - 4), y0, min(w, b + 4), y1))
        glyph.save(f"{out}\\b{bi}_{i:02d}.png")
    strip.save(f"{out}\\band{bi}.png")
