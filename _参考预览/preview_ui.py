# -*- coding: utf-8 -*-
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(r"E:\ZhangYunhao_Project04")
keys = root / "Assets" / "Game" / "Resources" / "Keyboard"
letters = {p.stem: Image.open(p).convert("RGBA") for p in (keys / "Letters").glob("*.png")}
sprites = {p.stem: Image.open(p).convert("RGBA") for p in keys.glob("*.png")}
box = Image.open(root / "Assets" / "Game" / "Resources" / "Dialogue" / "Box.png").convert("RGBA")

pitch, key_w, key_h = 94, 86, 65
panel = (1180, 560)
paper = Image.new("RGBA", panel, (0, 0, 0, 0))
paper.alpha_composite(sprites["Frame"].resize(panel, Image.Resampling.LANCZOS))
ox, oy = panel[0] / 2, panel[1] / 2
icons = {"W": "Up", "A": "Left", "S": "Down", "D": "Right", "L": "Eye", "B": "Heart"}
rows = {
    "QWERTYUIOP": (124, 0),
    "ASDFGHJKL": (41, key_w * 0.25),
    "ZXCVBNM": (-41, key_w * 0.75),
}

def paste_key(cx, cy, width, letter, icon_name, mark):
    key = sprites["Key"].resize((int(width), key_h), Image.Resampling.LANCZOS)
    x = int(ox + cx - width / 2)
    y = int(oy - cy - key_h / 2)
    paper.alpha_composite(key, (x, y))
    art = sprites[icon_name] if icon_name else letters.get(letter)
    if art is not None:
        pad_x, pad_y = (8, 5) if icon_name else (10, 6)
        box_w, box_h = width - pad_x * 2, key_h - pad_y * 2
        scale = min(box_w / art.width, box_h / art.height)
        iw, ih = max(1, int(art.width * scale)), max(1, int(art.height * scale))
        resized = art.resize((iw, ih), Image.Resampling.LANCZOS)
        paper.alpha_composite(resized, (x + (int(width) - iw) // 2, y + (key_h - ih) // 2))
    if mark:
        ImageDraw.Draw(paper).rectangle((x + width - 16, y + 4, x + width - 6, y + 14), fill=(242, 199, 38, 255))

for name, (row_y, shift) in rows.items():
    for i, letter in enumerate(name):
        paste_key((i - 4.5) * pitch + shift, row_y, key_w, letter, icons.get(letter), letter == "L")
paste_key(0, -136, pitch * 4 + key_w, "", "Jump", False)

screen = Image.new("RGB", (1920, 1080), (78, 86, 92))
screen.paste(paper, ((1920 - panel[0]) // 2, (1080 - panel[1]) // 2), paper)
screen.save(root / "_参考预览" / "键盘缩小.png")

dialogue = Image.new("RGB", (1920, 1080), (78, 86, 92))
dsize = (980, 358)
frame = box.resize(dsize, Image.Resampling.LANCZOS)
dx, dy = (1920 - dsize[0]) // 2, 1080 - dsize[1] - 18
dialogue.paste(frame, (dx, dy), frame)
font = ImageFont.truetype(r"C:\Windows\Fonts\STXINGKA.TTF", 32)
draw = ImageDraw.Draw(dialogue)
text = "唔……好困啊，是该睡觉的时候了"
draw.text((dx + 56, dy + 118), text, fill=(12, 10, 8), font=font)
dialogue.save(root / "_参考预览" / "对话手写.png")
print("saved")
