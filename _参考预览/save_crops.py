from pathlib import Path
from PIL import Image

src = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\1795331678398.png").convert("RGBA")
frame = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\1795331723505.png").convert("RGBA")
out = Path(r"E:\ZhangYunhao_Project04\_参考预览\键盘切片")
out.mkdir(exist_ok=True)

def crop(im, box, name):
    im.crop(box).save(out / name)
    print(name, box)

crop(src, (280, 90, 520, 360), "heart.png")
crop(src, (680, 290, 980, 520), "key.png")
crop(src, (1100, 100, 1900, 520), "marks.png")
crop(src, (1240, 230, 1420, 340), "curve.png")
crop(src, (1480, 280, 1720, 430), "eye.png")
# outer frame, trim whitespace later
bbox = frame.getbbox()
print("frame bbox", bbox)
frame.crop(bbox).save(out / "frame.png")
