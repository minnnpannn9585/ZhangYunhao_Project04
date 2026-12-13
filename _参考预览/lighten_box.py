from pathlib import Path
from PIL import Image

src = Path(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Dialogue\Box.png")
im = Image.open(src).convert("RGBA")
px = im.load()
w, h = im.size
for y in range(h):
    for x in range(w):
        r, g, b, a = px[x, y]
        if a < 20:
            px[x, y] = (0, 0, 0, 0)
            continue
        # 比现在的近黑浅一档，线还在，不回到原来的淡铅笔。
        px[x, y] = (118, 114, 108, min(a, 210))
im.save(src)
preview = Image.new("RGB", (w, h), (244, 240, 230))
preview.paste(im, mask=im.split()[-1])
dest = Path(r"E:\ZhangYunhao_Project04\_参考预览\对话框_淡线.png")
preview.thumbnail((980, 400))
preview.save(dest)
print(dest, preview.size)
