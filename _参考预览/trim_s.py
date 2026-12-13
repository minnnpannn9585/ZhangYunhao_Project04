from PIL import Image

s = Image.open(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard\Letters\S.png").convert("RGBA")
w, h = s.size
px = s.load()
on = False
for y in range(h):
    inked = any(px[x, y][3] > 20 for x in range(w))
    if inked and not on:
        a = y
        on = True
    elif not inked and on:
        print("s", a, y)
        on = False
if on:
    print("s", a, h)

eyes = Image.open(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard\Eyes.png").convert("RGBA")
eyes.crop((0, 0, 185, eyes.height)).save(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard\Eyes.png")
print("eyes cropped")
