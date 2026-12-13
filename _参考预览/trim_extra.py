from PIL import Image

def columns(path):
    im = Image.open(path).convert("RGBA")
    w, h = im.size
    px = im.load()
    runs = []
    on = False
    for x in range(w):
        inked = any(px[x, y][3] > 20 for y in range(h))
        if inked and not on:
            a = x
            on = True
        elif not inked and on:
            runs.append((a, x))
            on = False
    if on:
        runs.append((a, w))
    print(path.split("\\")[-1], w, h, runs)

columns(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard\Letters\S.png")
columns(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard\Eyes.png")
