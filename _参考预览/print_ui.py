# -*- coding: utf-8 -*-
"""把手写句子、键顶字母和对话框名牌改成 Arial。键框里的实心黑改成白。"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

root = Path(r"E:\ZhangYunhao_Project04")
font_path = Path(r"C:\Windows\Fonts\arial.ttf")
font = ImageFont.truetype(str(font_path), 64)

notes = {
    "LookHere": "Umm... Hey, look here. This place seems a bit special, not quite like the others. Sorry, I can only talk to you like this. I can hardly sense you anymore. You okay?",
    "GetIt": "Umm, I get it. You might be having some trouble over there too, right? Don't worry about me. This should be the last stage designed by that person. Success is just around the corner. Let's keep going!",
    "PrettyEasy": "This is pretty easy, right?",
    "Haha": "Haha, I actually don't know how things are on your end, but it looks like we're going smoothly.",
    "Actually": "I actually have a few other things I want to say to you, but let's wait until everything's over.",
    "LetsGo": "Let's go!",
}


def ink(im):
    im = im.convert("RGBA")
    px = im.getdata()
    opaque = sum(1 for p in px if p[3] > 20)
    dark = sum(1 for p in px if p[3] > 20 and p[0] + p[1] + p[2] < 80)
    return im.size, im.getpixel((im.width // 2, im.height // 2)), opaque, dark, len(px)


def wrap(text, face, width):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if face.getlength(trial) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def fit_block(text, width, height):
    margin_x = int(width * 0.06)
    margin_y = int(height * 0.08)
    box_w = width - margin_x * 2
    box_h = height - margin_y * 2
    chosen = None
    for size in range(max(18, min(width, height) // 2), 16, -2):
        face = ImageFont.truetype(str(font_path), size)
        lines = wrap(text, face, box_w)
        gap = int(size * 0.28)
        total = 0
        for line in lines:
            bbox = face.getbbox(line)
            total += bbox[3] - bbox[1]
        total += gap * (len(lines) - 1)
        widest = max(face.getlength(line) for line in lines)
        if total <= box_h and widest <= box_w:
            chosen = (face, lines, gap, total)
            break
    if chosen is None:
        face = ImageFont.truetype(str(font_path), 18)
        lines = wrap(text, face, box_w)
        chosen = (face, lines, 4, box_h)
    return chosen, margin_x, margin_y


def paint_note(text, size):
    image = Image.new("RGB", size, (255, 255, 255))
    draw = ImageDraw.Draw(image)
    (face, lines, gap, total), margin_x, margin_y = fit_block(text, size[0], size[1])
    y = (size[1] - total) / 2
    for line in lines:
        bbox = face.getbbox(line)
        line_w = bbox[2] - bbox[0]
        line_h = bbox[3] - bbox[1]
        x = (size[0] - line_w) / 2 - bbox[0]
        draw.text((x, y - bbox[1]), line, font=face, fill=(20, 18, 16))
        y += line_h + gap
    return image


def paint_letter(letter, size, color):
    image = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    for size_px in range(int(min(size) * 0.82), 12, -2):
        face = ImageFont.truetype(str(font_path), size_px)
        bbox = face.getbbox(letter)
        if bbox[2] - bbox[0] <= size[0] * 0.86 and bbox[3] - bbox[1] <= size[1] * 0.86:
            x = (size[0] - (bbox[2] - bbox[0])) / 2 - bbox[0]
            y = (size[1] - (bbox[3] - bbox[1])) / 2 - bbox[1]
            draw.text((x, y), letter, font=face, fill=color)
            return image
    return image


def whiten_frame(path):
    image = Image.open(path).convert("RGBA")
    px = image.load()
    changed = 0
    for y in range(image.height):
        for x in range(image.width):
            r, g, b, a = px[x, y]
            if a < 16:
                continue
            if r + g + b < 90:
                px[x, y] = (255, 255, 255, 255)
                changed += 1
    image.save(path)
    return changed


print("key", ink(Image.open(root / "Assets/Game/Resources/Keyboard/Key.png")))
print("frame", ink(Image.open(root / "Assets/Game/Resources/Keyboard/Frame.png")))
print("box", ink(Image.open(root / "Assets/Game/Resources/Dialogue/Box.png")))
sample = Image.open(root / "Assets/Game/Resources/Keyboard/Engraved/A.png")
print("engrave", ink(sample))

tex_dir = root / "Assets/Game/Textures/Level4Notes"
preview = root / "_参考预览" / "关卡4纸"
for name, text in notes.items():
    current = Image.open(tex_dir / f"{name}.png")
    painted = paint_note(text, current.size)
    painted.save(preview / f"统一_{name}.png")
    ImageOps.mirror(painted).save(tex_dir / f"{name}.png")
    print("note", name, current.size)

engrave_dir = root / "Assets/Game/Resources/Keyboard/Engraved"
blue = (22, 58, 190, 255)
for path in sorted(engrave_dir.glob("*.png")):
    src = Image.open(path)
    paint_letter(path.stem, src.size, blue).save(path)
print("letters", len(list(engrave_dir.glob("*.png"))))

box_path = root / "Assets/Game/Resources/Dialogue/Box.png"
box = Image.open(box_path).convert("RGBA")
clean = Image.new("RGBA", box.size, (255, 255, 255, 255))
draw = ImageDraw.Draw(clean)
stroke = max(4, box.width // 180)
draw.rectangle((stroke, stroke, box.width - stroke, box.height - stroke), outline=(90, 90, 96, 255), width=stroke)
plate_w = int(box.width * 0.18)
plate_h = int(box.height * 0.22)
draw.rectangle((stroke, stroke, stroke + plate_w, stroke + plate_h), outline=(90, 90, 96, 255), width=stroke)
face = ImageFont.truetype(str(font_path), int(plate_h * 0.42))
bbox = face.getbbox("BLUE")
tx = stroke + (plate_w - (bbox[2] - bbox[0])) / 2 - bbox[0]
ty = stroke + (plate_h - (bbox[3] - bbox[1])) / 2 - bbox[1]
draw.text((tx, ty), "BLUE", font=face, fill=(20, 18, 16, 255))
clean.save(box_path)
print("box saved", box.size)

print("skip frame rewrite; borders stay")
