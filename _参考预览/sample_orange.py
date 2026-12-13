from PIL import Image

im = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\头部视频\head.jpg").convert("RGB")
px = im.load()
w, h = im.size
# upper half of the orange, skip the brightest highlight
vals = []
for y in range(8, int(h * 0.42)):
    for x in range(10, w - 10):
        r, g, b = px[x, y]
        if r > 170 and r > g + 30 and b < 120 and g > 60:
            vals.append((r, g, b))
vals.sort(key=lambda c: c[0] + c[1] + c[2])
print("count", len(vals), "size", w, h)
if vals:
    n = len(vals)
    for name, i in (("dark", int(n * 0.2)), ("mid", n // 2), ("lit", int(n * 0.75))):
        r, g, b = vals[i]
        print(name, r, g, b, "unity", round(r / 255, 3), round(g / 255, 3), round(b / 255, 3))
