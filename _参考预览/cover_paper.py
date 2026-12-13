# -*- coding: utf-8 -*-
"""字放大到能铺满整张薄片。一张不够就重复，纸面提亮，留下纸纹。"""
import random
import re
from pathlib import Path
from PIL import Image, ImageOps

root = Path(r"E:\ZhangYunhao_Project04")
preview = root / "_参考预览" / "关卡4纸"
tex_dir = root / "Assets" / "Game" / "Textures" / "Level4Notes"
mat_dir = root / "Assets" / "Game" / "Materials"
scene_path = root / "Assets" / "Game" / "Scenes" / "Level4.unity"

# 宽沿薄片的 X，高沿薄片的 Z。一张手写尽量大，剩下的地方用同一张重复铺满。
pads = {
    "LookHere": (5.0, 10.0),
    "GetIt": (4.0, 4.0),
    "PrettyEasy": (1.8, 1.8),
    "Haha": (1.8, 1.8),
    "Actually": (1.8, 1.8),
    "LetsGo": (1.8, 1.8),
}


def clamp(v):
    return 0 if v < 0 else 255 if v > 255 else int(v)


def paperize(im):
    im = im.convert("RGB")
    px = im.load()
    w, h = im.size
    rnd = random.Random(11)
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            if lum >= 148:
                t = 0.62
                nr = r * (1 - t) + 250 * t
                ng = g * (1 - t) + 244 * t
                nb = b * (1 - t) + 228 * t
                grain = rnd.uniform(-8, 8)
                px[x, y] = (clamp(nr + grain), clamp(ng + grain * 0.85), clamp(nb + grain * 0.65))
            else:
                px[x, y] = (clamp(r * 0.9 + 4), clamp(g * 0.88 + 4), clamp(b * 0.86 + 3))
    return im


def tiling(img_w, img_h, pad_w, pad_d):
    aspect = img_w / img_h
    tile_w = min(pad_w, pad_d * aspect)
    tile_h = tile_w / aspect
    return pad_w / tile_w, pad_d / tile_h, tile_w, tile_h


def set_albedo_scale(text, sx, sy):
    lines = text.splitlines()
    out = []
    prop = ""
    scale = "{x: %.4f, y: %.4f}" % (sx, sy)
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("- _") or stripped.startswith("- unity_"):
            prop = stripped
        if stripped.startswith("m_Scale:") and prop in ("- _BaseMap:", "- _MainTex:"):
            indent = line[: line.index("m_Scale:")]
            line = indent + "m_Scale: " + scale
        out.append(line)
    return "\n".join(out) + "\n"


for name, (pad_w, pad_d) in pads.items():
    src = Image.open(preview / f"统一_{name}.png")
    bright = paperize(src)
    bright.save(preview / f"统一_{name}.png")
    ImageOps.mirror(bright).save(tex_dir / f"{name}.png")
    rx, ry, tw, th = tiling(bright.width, bright.height, pad_w, pad_d)
    mat_path = mat_dir / f"Level4{name}.mat"
    mat_path.write_text(set_albedo_scale(mat_path.read_text(encoding="utf-8"), rx, ry), encoding="utf-8")
    print(f"{name} tile {tw:.2f}m x {th:.2f}m  repeat {rx:.2f} x {ry:.2f}")

text = scene_path.read_text(encoding="utf-8")
parts = text.split("\n--- ")
header, docs = parts[0], parts[1:]
note_ids = set()
for doc in docs:
    if re.search(r"\n  m_Name: Note\s*$", doc, re.M):
        for fid in re.findall(r"component: \{fileID: (\d+)\}", doc):
            note_ids.add(fid)
fixed = []
for doc in docs:
    head = doc.splitlines()[0]
    fid = re.search(r"&(\d+)", head)
    if fid and fid.group(1) in note_ids and doc.startswith("!u!4"):
        doc = re.sub(
            r"m_LocalScale: \{x: [-\d.]+, y: [-\d.]+, z: [-\d.]+\}",
            "m_LocalScale: {x: 1, y: 1, z: 1}",
            doc,
            count=1,
        )
    fixed.append(doc)
scene_path.write_text(header + "\n--- " + "\n--- ".join(fixed), encoding="utf-8")
print("notes scaled", len(note_ids))
