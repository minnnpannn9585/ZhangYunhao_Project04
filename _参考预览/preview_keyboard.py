# -*- coding: utf-8 -*-
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

folder = Path(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard")
sprites = {p.name: Image.open(p).convert("RGBA") for p in folder.glob("*.png")}
pitch, key_w, key_h = 100, 90, 70
panel = (1240, 640)
paper = Image.new("RGBA", panel, (247, 245, 237, 245))
paper.alpha_composite(sprites["Frame.png"].resize(panel, Image.Resampling.LANCZOS))
draw = ImageDraw.Draw(paper)
font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 28)
small = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 22)
ox, oy = panel[0] / 2, panel[1] / 2


def nine(im, size, border):
    l, t, r, b = border
    w, h = im.size
    dw, dh = size
    out = Image.new("RGBA", size, (0, 0, 0, 0))
    src = [
        (0, 0, l, t), (l, 0, w - r, t), (w - r, 0, w, t),
        (0, t, l, h - b), (l, t, w - r, h - b), (w - r, t, w, h - b),
        (0, h - b, l, h), (l, h - b, w - r, h), (w - r, h - b, w, h),
    ]
    dst = [
        (0, 0, l, t), (l, 0, dw - r, t), (dw - r, 0, dw, t),
        (0, t, l, dh - b), (l, t, dw - r, dh - b), (dw - r, t, dw, dh - b),
        (0, dh - b, l, dh), (l, dh - b, dw - r, dh), (dw - r, dh - b, dw, dh),
    ]
    for s, d in zip(src, dst):
        piece = im.crop(s)
        if piece.size != (d[2] - d[0], d[3] - d[1]) and (d[2] - d[0]) > 0 and (d[3] - d[1]) > 0:
            piece = piece.resize((d[2] - d[0], d[3] - d[1]), Image.Resampling.LANCZOS)
        out.alpha_composite(piece, (d[0], d[1]))
    return out


def paste_key(cx, cy, width, letter, icon_name, mark):
    key = sprites["Key.png"].resize((int(width), key_h), Image.Resampling.LANCZOS)
    x = int(ox + cx - width / 2)
    y = int(oy - cy - key_h / 2)
    paper.alpha_composite(key, (x, y))
    if icon_name:
        icon = sprites[icon_name]
        box_w, box_h = width - 24, key_h - 16
        scale = min(box_w / icon.width, box_h / icon.height)
        iw, ih = max(1, int(icon.width * scale)), max(1, int(icon.height * scale))
        resized = icon.resize((iw, ih), Image.Resampling.LANCZOS)
        paper.alpha_composite(resized, (x + (int(width) - iw) // 2, y + (key_h - ih) // 2))
    else:
        bbox = draw.textbbox((0, 0), letter, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text((x + (width - tw) / 2, y + (key_h - th) / 2 - 2), letter, fill=(30, 26, 22, 255), font=font)
    if mark:
        draw.rectangle((x + width - 22, y + 6, x + width - 8, y + 20), fill=(242, 199, 38, 255))


rows = {
    "QWERTYUIOP": (132, 0),
    "ASDFGHJKL": (44, key_w * 0.25),
    "ZXCVBNM": (-44, key_w * 0.75),
}
icons = {"W": "Up.png", "A": "Left.png", "S": "Down.png", "D": "Right.png", "L": "Eye.png", "B": "Heart.png"}
for letters, (row_y, shift) in rows.items():
    for i, letter in enumerate(letters):
        paste_key((i - 4.5) * pitch + shift, row_y, key_w, letter, icons.get(letter), letter == "L")
paste_key(0, -148, pitch * 4 + key_w, "", "Jump.png", False)
note = "小方块手里是空的"
bbox = draw.textbbox((0, 0), note, font=small)
draw.text(((panel[0] - (bbox[2] - bbox[0])) / 2, panel[1] - 48), note, fill=(30, 26, 22, 255), font=small)
out = Path(r"E:\ZhangYunhao_Project04\_参考预览\键盘界面.png")
paper.convert("RGB").save(out)
print(out)
