from pathlib import Path
from PIL import Image

src = Path(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard\Letters")
out = Path(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard\Engraved")
out.mkdir(parents=True, exist_ok=True)
blue = (30, 90, 255)
for path in src.glob("*.png"):
    im = Image.open(path).convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 16:
                px[x, y] = (0, 0, 0, 0)
                continue
            px[x, y] = (blue[0], blue[1], blue[2], min(255, a))
    im.save(out / path.name)
print("letters", len(list(out.glob('*.png'))))
