# -*- coding: utf-8 -*-
"""抠出手写句子，变透明、加粗加深，并加深已经在游戏里的手绘。"""
import re
from pathlib import Path
from PIL import Image, ImageFilter

root = Path(r"E:\ZhangYunhao_Project04")
named = root / "_参考预览" / "手写句子" / "名"
cuts = root / "_参考预览" / "手写句子" / "切"
pages = root / "_参考预览" / "手写句子"
out = root / "Assets" / "Game" / "Resources" / "Dialogue" / "Lines"
meta_src = (root / "Assets" / "Game" / "Resources" / "Keyboard" / "Jump.png.meta").read_text(encoding="utf-8")

def page_box(page, box):
    im = Image.open(pages / page).convert("RGB")
    return im.crop(box)

sources = {
    "Bandage": cuts / "1795406060871_00.png",
    "Stop": cuts / "1795406060871_01.png",
    "Better": cuts / "1795406060871_02.png",
    "DontGo": cuts / "1795406060871_03.png",
    "Move": cuts / "1795406060871_05.png",
    "FindExit": named / "FindExit.png",
    "Dots": page_box("1795406060871.png", (160, 400, 780, 490)),
    "Waiting": page_box("1795406060871.png", (160, 500, 1500, 640)),
    "Damn": page_box("1795406060871.png", (1480, 470, 1980, 650)),
    "Tch": page_box("1795406060871.png", (160, 760, 480, 870)),
    "Hah": cuts / "1795406305128_00.png",
    "Teach": cuts / "1795406305128_03.png",
    "Enter": cuts / "1795406414760_00.png",
    "NextDream": cuts / "1795406414760_06.png",
    "Dream": named / "Dream.png",
    "Tricks": named / "Tricks.png",
    "Farther": named / "Farther.png",
    "LastBreath": named / "LastBreath.png",
    "KeepBreathing": named / "KeepBreathing.png",
    "PickUp": named / "PickUp.png",
    "PutDown": named / "PutDown.png",
    "Platforms": named / "Platforms.png",
    "SeeSaying": named / "SeeSaying.png",
    "Trouble": named / "Trouble.png",
    "Without": named / "Without.png",
    "Sigh": named / "Sigh.png",
    "Noticed": named / "Noticed.png",
    "NotMuchTime": named / "NotMuchTime.png",
    "Handle": named / "Handle.png",
    "Hassle": named / "Hassle.png",
    "Myself": named / "Myself.png",
    "OhNo": named / "OhNo.png",
    "Eyes": named / "Eyes.png",
    "PressZ": named / "PressZ.png",
    "Left": named / "Left.png",
    "PressR": named / "PressR.png",
    "First": page_box("1795406493956.png", (150, 70, 560, 250)),
    "N2": cuts / "1795406493956_01.png",
    "N3": cuts / "1795406493956_02.png",
    "N4": cuts / "1795406493956_03.png",
    "N5": cuts / "1795406493956_04.png",
    "N6": cuts / "1795406493956_05.png",
    "N7": cuts / "1795406493956_06.png",
    "N8": cuts / "1795406493956_07.png",
    "Scribble": cuts / "1795408148578_00.png",
    "Thanks": cuts / "1795408148578_01.png",
}

def trim_white(im):
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    minx, miny, maxx, maxy = w, h, 0, 0
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 10 or min(r, g, b) > 236:
                px[x, y] = (0, 0, 0, 0)
                continue
            shade = 255 - min(r, g, b)
            alpha = min(255, int(shade * 4.2))
            if alpha < 28:
                px[x, y] = (0, 0, 0, 0)
                continue
            px[x, y] = (20, 24, 36, alpha)
            minx, miny = min(minx, x), min(miny, y)
            maxx, maxy = max(maxx, x), max(maxy, y)
    if maxx <= minx:
        return im
    return im.crop((max(0, minx - 8), max(0, miny - 8), min(w, maxx + 9), min(h, maxy + 9)))

def thicken(im, passes=1):
    im = im.convert("RGBA")
    for _ in range(passes):
        px = im.load()
        w, h = im.size
        mark = bytearray(w * h)
        for y in range(h):
            for x in range(w):
                r, g, b, a = px[x, y]
                if a > 50:
                    mark[y * w + x] = 1
        grown = bytearray(mark)
        for y in range(h):
            for x in range(w):
                if not mark[y * w + x]:
                    continue
                for dy in (-1, 0, 1):
                    yy = y + dy
                    if yy < 0 or yy >= h:
                        continue
                    for dx in (-1, 0, 1):
                        xx = x + dx
                        if 0 <= xx < w:
                            grown[yy * w + xx] = 1
        for y in range(h):
            for x in range(w):
                if not grown[y * w + x]:
                    r, g, b, a = px[x, y]
                    if a < 40:
                        px[x, y] = (0, 0, 0, 0)
                    continue
                r, g, b, a = px[x, y]
                if a > 40 and b > r + 25 and b > 80:
                    px[x, y] = (18, 46, 150, 255)
                else:
                    px[x, y] = (18, 20, 28, 255)
    return im

out.mkdir(parents=True, exist_ok=True)
preview = root / "_参考预览" / "手写句子" / "完成"
preview.mkdir(parents=True, exist_ok=True)
i = 1
for name, src in sources.items():
    im = src if isinstance(src, Image.Image) else Image.open(src)
    done = thicken(trim_white(im), 1)
    done.save(out / (name + ".png"))
    done.save(preview / (name + ".png"))
    guid = f"c4a4e4ee{i:08x}4e4a9c3d5f1a8b7e"
    meta = meta_src.replace("6ce3054567354b8f8d4d25131c5f5226", guid, 1)
    (out / (name + ".png.meta")).write_text(meta, encoding="utf-8")
    i += 1
    print(name, done.size)

def thicken_file(path, paper=False):
    im = Image.open(path).convert("RGBA")
    if paper:
        px = im.load()
        w, h = im.size
        mark = bytearray(w * h)
        for y in range(h):
            for x in range(w):
                r, g, b, a = px[x, y]
                if min(r, g, b) < 120:
                    mark[y * w + x] = 1
        grown = bytearray(mark)
        for y in range(h):
            for x in range(w):
                if not mark[y * w + x]:
                    continue
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        yy, xx = y + dy, x + dx
                        if 0 <= yy < h and 0 <= xx < w:
                            grown[yy * w + xx] = 1
        for y in range(h):
            for x in range(w):
                if grown[y * w + x] and mark[y * w + x]:
                    px[x, y] = (20, 22, 30, 255)
                elif grown[y * w + x]:
                    r, g, b, a = px[x, y]
                    px[x, y] = (max(0, r - 40), max(0, g - 40), max(0, b - 30), a)
        im.save(path)
        return
    thicken(im, 1).save(path)

res = root / "Assets" / "Game" / "Resources"
n = 0
for folder in [res / "Keyboard", res / "Dialogue", res / "对话图片"]:
    for path in folder.rglob("*.png"):
        if "Lines" in path.parts:
            continue
        thicken_file(path)
        n += 1
notes = root / "Assets" / "Game" / "Textures" / "Level4Notes"
if notes.exists():
    for path in notes.glob("*.png"):
        thicken_file(path, paper=True)
        n += 1
print("darkened", n)
