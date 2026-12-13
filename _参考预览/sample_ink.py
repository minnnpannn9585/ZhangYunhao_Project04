from PIL import Image
from pathlib import Path

files = [
    Path(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard\Key.png"),
    Path(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard\Frame.png"),
    Path(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard\Eye.png"),
    Path(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard\Letters\Q.png"),
    Path(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Dialogue\Box.png"),
]
for path in files:
    im = Image.open(path).convert("RGBA")
    px = im.load()
    samples = []
    for y in range(0, im.height, 3):
        for x in range(0, im.width, 3):
            r, g, b, a = px[x, y]
            if a > 20:
                samples.append((r, g, b, a))
    if not samples:
        print(path.name, "empty")
        continue
    n = len(samples)
    avg = tuple(sum(s[i] for s in samples) // n for i in range(4))
    darkest = min(samples, key=lambda s: s[0] + s[1] + s[2] - s[3])
    print(path.name, "n", n, "avg", avg, "dark", darkest)
