from pathlib import Path
from PIL import Image

folder = Path(r"C:\Users\s't'q\.cursor\projects\e-ZhangYunhao-Project04\assets")
for p in sorted(folder.iterdir()):
    if p.suffix.lower() not in {".jpg", ".png", ".jpeg"}:
        continue
    im = Image.open(p)
    print(p.name, im.size, im.mode)
