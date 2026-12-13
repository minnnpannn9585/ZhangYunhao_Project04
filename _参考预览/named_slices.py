from pathlib import Path
from PIL import Image

out = Path(r"E:\ZhangYunhao_Project04\_参考预览\手写句子\名")
out.mkdir(parents=True, exist_ok=True)
pages = Path(r"E:\ZhangYunhao_Project04\_参考预览\手写句子")

def cut(page, name, box):
    im = Image.open(pages / page).convert("RGB")
    im.crop(box).save(out / (name + ".png"))
    print(name, box)

# level 1 leftovers
p = "1795406060871.png"
cut(p, "Dots", (150, 410, 700, 520))
cut(p, "Waiting", (150, 500, 1400, 620))
cut(p, "Damn", (1250, 430, 1980, 640))
cut(p, "Tch", (150, 790, 500, 900))
cut(p, "FindExit", (150, 860, 1700, 1020))

# level 2 open
p = "1795406305128.png"
cut(p, "Dream", (60, 250, 1990, 470))
cut(p, "Tricks", (60, 450, 1990, 660))
cut(p, "Farther", (60, 640, 1990, 860))
cut(p, "LastBreath", (60, 990, 1990, 1280))
cut(p, "KeepBreathing", (60, 1240, 1990, 1490))

# level 2 teach
p = "1795406414760.png"
cut(p, "PickUp", (80, 360, 1990, 620))
cut(p, "PutDown", (80, 680, 1990, 900))
cut(p, "Platforms", (80, 940, 1990, 1280))

# level 3 before
p = "1795407980671.png"
cut(p, "SeeSaying", (60, 100, 1980, 280))
cut(p, "Trouble", (60, 260, 1400, 430))
cut(p, "Without", (60, 400, 1980, 680))
cut(p, "Sigh", (60, 620, 700, 820))
cut(p, "Noticed", (60, 780, 1600, 980))
cut(p, "NotMuchTime", (60, 960, 1980, 1490))

# level 3 after / inside
p = "1795408105990.png"
cut(p, "Handle", (60, 110, 1800, 340))
cut(p, "Hassle", (60, 360, 1600, 560))
cut(p, "Myself", (60, 540, 1800, 780))
cut(p, "OhNo", (60, 820, 700, 1020))
cut(p, "Eyes", (60, 980, 1980, 1250))
cut(p, "PressZ", (60, 1200, 500, 1420))
cut(p, "Left", (480, 1200, 900, 1420))
cut(p, "PressR", (860, 1180, 1500, 1450))

# numbers, left column and right column
p = "1795406493956.png"
cut(p, "First", (140, 80, 620, 250))
cut(p, "N2", (140, 270, 700, 450))
cut(p, "N3", (140, 450, 700, 760))
cut(p, "N4", (140, 800, 650, 980))
cut(p, "N5", (140, 960, 650, 1120))
cut(p, "N6", (680, 80, 1400, 260))
cut(p, "N7", (680, 250, 1500, 480))
cut(p, "N8", (680, 450, 1900, 780))
