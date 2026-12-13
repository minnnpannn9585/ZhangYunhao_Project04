from pathlib import Path
from PIL import Image

src = Path(r"C:\Users\s't'q\Downloads\1795403734216.psd")
im = Image.open(src)
print(im.size, im.mode)
flat = im.convert("RGBA")
dest = Path(r"E:\ZhangYunhao_Project04\_参考预览\1795403734216.png")
flat.save(dest)
print("saved", dest, flat.size)
