from PIL import Image
im = Image.open(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard\Key.png").convert("RGBA")
w, h = im.size
px = im.load()
cols = []
rows = []
for x in range(w):
    if any(px[x, y][3] > 20 for y in range(h)):
        cols.append(x)
for y in range(h):
    if any(px[x, y][3] > 20 for x in range(w)):
        rows.append(y)
print("size", w, h)
print("x", cols[0], cols[-1], "y", rows[0], rows[-1])
# thickness: first gap in the border
def gap(indexes):
    breaks = []
    for a, b in zip(indexes, indexes[1:]):
        if b > a + 2:
            breaks.append((a, b))
    return breaks[:6], breaks[-4:]
print("x gaps", gap(cols))
print("y gaps", gap(rows))
