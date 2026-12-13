from PIL import Image

def rows(path, y0, y1, x0=0, x1=None):
    im = Image.open(path).convert("RGB")
    px = im.load()
    w = im.size[0]
    if x1 is None:
        x1 = w
    print(path.split("\\")[-1], y0, y1)
    blank = 0
    for y in range(y0, y1):
        hit = 0
        for x in range(x0, x1, 3):
            r, g, b = px[x, y]
            if min(r, g, b) < 200:
                hit += 1
        if hit < 3:
            blank += 1
        else:
            if blank > 8:
                print("  gap ending", y, "len", blank)
            blank = 0

base = r"E:\ZhangYunhao_Project04\_参考预览\手写句子"
rows(base + r"\1795406060871.png", 400, 620)
rows(base + r"\1795406060871.png", 760, 1000)
rows(base + r"\1795406305128.png", 250, 680)
rows(base + r"\1795406305128.png", 980, 1500)
rows(base + r"\1795406414760.png", 350, 900)
rows(base + r"\1795407980671.png", 100, 650)
rows(base + r"\1795407980671.png", 780, 1500)
rows(base + r"\1795408105990.png", 850, 1400)
