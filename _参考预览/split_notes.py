# -*- coding: utf-8 -*-
"""按横线行距切开手写。只做整图等比，不把某一段单独拉变形。"""
from pathlib import Path
from PIL import Image

src_dir = Path(r"C:\Users\s't'q\.cursor\projects\e-ZhangYunhao-Project04\assets")
out = Path(r"E:\ZhangYunhao_Project04\_参考预览\关卡4纸")
out.mkdir(parents=True, exist_ok=True)

files = {
    "look": src_dir / "IMG_20261123_112834-48e8db57-ce49-46d4-9712-cf53ccae705f.jpg",
    "getit": src_dir / "IMG_20261123_112909-2c55bb87-6f9b-4d6f-aa7e-ce2ed626dc7d.jpg",
    "easy_haha": src_dir / "e70e44eba0ae8242ce39e15ab5a72ca3_750-3ff86132-9a5f-4ff7-bcec-e005cb2c7536.png",
    "actually_go": src_dir / "b82ba3b4794e45e80abf119c43e60db8_750-46a2c5ab-b971-422e-9076-5d0c5af011c1.png",
}


def pixels(im):
    rgb = im.convert("RGB")
    return rgb, rgb.load(), rgb.size


def is_ink(px, x, y):
    r, g, b = px[x, y]
    if b > r + 15 and b > 140 and r > 150:
        return False
    return r < 145 and g < 145 and b < 155


def is_blue(px, x, y, w):
    # 一行里蓝像素占比
    hit = 0
    step = max(1, w // 200)
    for x in range(0, w, step):
        r, g, b = px[x, y]
        if b > r + 12 and b > 130 and r > 140 and g > 140:
            hit += 1
    return hit / max(1, (w + step - 1) // step) > 0.22


def line_pitch(px, w, h):
    centers = []
    y = 0
    while y < h:
        if is_blue(px, y if False else 0, y, w) or is_blue_row(px, y, w):
            y1 = y
            while y1 < h and is_blue_row(px, y1, w):
                y1 += 1
            centers.append((y + y1 - 1) / 2)
            y = y1
        else:
            y += 1
    if len(centers) < 2:
        return None, centers
    gaps = [centers[i + 1] - centers[i] for i in range(len(centers) - 1)]
    gaps.sort()
    return gaps[len(gaps) // 2], centers


def is_blue_row(px, y, w):
    hit = 0
    step = max(1, w // 180)
    count = 0
    for x in range(0, w, step):
        r, g, b = px[x, y]
        count += 1
        if b > r + 12 and b > 125 and r > 135 and g > 135:
            hit += 1
    return count > 0 and hit / count > 0.2


def row_ink(px, y, w):
    hit = 0
    step = 2
    for x in range(0, w, step):
        if is_ink(px, x, y):
            hit += 1
    return hit


def blocks(px, w, h, min_gap):
    spans = []
    start = None
    gap = 0
    for y in range(h):
        on = row_ink(px, y, w) > 4
        if on:
            if start is None:
                start = y
            gap = 0
        elif start is not None:
            gap += 1
            if gap >= min_gap:
                spans.append((start, y - gap + 1))
                start = None
                gap = 0
    if start is not None:
        spans.append((start, h))
    return spans


def trim(px, w, h, y0, y1, pad=16):
    minx, maxx, miny, maxy = w, 0, h, 0
    for y in range(y0, y1):
        for x in range(0, w, 1):
            if not is_ink(px, x, y):
                continue
            if x < minx:
                minx = x
            if x > maxx:
                maxx = x
            if y < miny:
                miny = y
            if y > maxy:
                maxy = y
    if maxx <= minx:
        return None
    return (
        max(0, minx - pad),
        max(0, miny - pad),
        min(w, maxx + pad + 1),
        min(h, maxy + pad + 1),
    )


for name, path in files.items():
    im = Image.open(path).convert("RGB")
    _, px, (w, h) = pixels(im)
    pitch, centers = line_pitch(px, w, h)
    gap = 22 if pitch is None else max(16, int(pitch * 0.45))
    spans = blocks(px, w, h, gap)
    print(name, im.size, "pitch", None if pitch is None else round(pitch, 1), "centers", [round(c, 1) for c in centers])
    print("  spans", spans)
    for i, (y0, y1) in enumerate(spans):
        box = trim(px, w, h, y0, y1)
        if box is None:
            continue
        crop = im.crop(box)
        crop.save(out / f"{name}_{i}.png")
        print(" ", i, crop.size)
