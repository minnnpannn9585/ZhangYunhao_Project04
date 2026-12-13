from pathlib import Path
from PIL import Image

src = Path(r"C:\Users\s't'q\Downloads\1795333801657.psd")
out = Path(r"E:\ZhangYunhao_Project04\_参考预览\1795333801657.png")
im = Image.open(src)
print(src.name, im.size, im.mode)
im.convert("RGBA").save(out)
print("saved", out)
