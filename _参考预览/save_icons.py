from pathlib import Path
from PIL import Image

marks = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\键盘切片\marks.png")
out = Path(r"E:\ZhangYunhao_Project04\_参考预览\键盘切片")
for name, box in {
    "up": (20, 10, 150, 210),
    "down": (140, 0, 290, 230),
    "left": (250, 30, 480, 150),
    "right": (490, 60, 780, 180),
    "jump": (60, 210, 300, 370),
}.items():
    marks.crop(box).save(out / f"{name}_try.png")
    print(name, box)
