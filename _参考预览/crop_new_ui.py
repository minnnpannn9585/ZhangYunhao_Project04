from PIL import Image

im = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\1795403734216.png")
out = r"E:\ZhangYunhao_Project04\_参考预览\新UI"
import os
os.makedirs(out, exist_ok=True)
crops = {
    "top": (140, 80, 760, 250),
    "boxes": (800, 250, 1400, 500),
    "line": (280, 490, 1850, 700),
    "arrow": (140, 120, 310, 240),
    "square": (540, 100, 740, 240),
}
for name, box in crops.items():
    im.crop(box).save(out + "\\" + name + ".png")
    print(name, box)
