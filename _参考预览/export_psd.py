from pathlib import Path
from PIL import Image

out = Path(r"E:\ZhangYunhao_Project04\_参考预览")
files = [
    Path(r"C:\Users\s't'q\Downloads\1795331678398.psd"),
    Path(r"C:\Users\s't'q\Downloads\1795331723505.psd"),
]
for src in files:
    im = Image.open(src)
    print(src.name, im.size, im.mode)
    flat = im.convert("RGBA")
    dest = out / (src.stem + ".png")
    flat.save(dest)
    print("saved", dest, flat.size)
