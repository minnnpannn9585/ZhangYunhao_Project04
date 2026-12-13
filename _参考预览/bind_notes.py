# -*- coding: utf-8 -*-
"""把手写按同一字高贴到关卡 4 的薄片上。只做整图等比，不按平台单独放大。"""
import math
import re
import shutil
from pathlib import Path
from PIL import Image, ImageOps

root = Path(r"E:\ZhangYunhao_Project04")
preview = root / "_参考预览" / "关卡4纸"
tex_dir = root / "Assets" / "Game" / "Textures" / "Level4Notes"
mat_dir = root / "Assets" / "Game" / "Materials"
scene_path = root / "Assets" / "Game" / "Scenes" / "Level4.unity"
meta_src = (root / "Assets" / "Game" / "Textures" / "Level1GrassCover.png.meta").read_text(encoding="utf-8")
paper = (mat_dir / "Level4Paper.mat").read_text(encoding="utf-8")

pieces = [
    ("LookHere", preview / "look_1.png", "StartPad", "c4a4e4cc00014e4a9c3d5f1a8b7e0001", "c4a4e4dd00014e4a9c3d5f1a8b7e0001"),
    ("GetIt", preview / "getit_0.png", "LandPad", "c4a4e4cc00014e4a9c3d5f1a8b7e0002", "c4a4e4dd00014e4a9c3d5f1a8b7e0002"),
    ("PrettyEasy", preview / "easy_haha_1.png", "ShiftStep_0", "c4a4e4cc00014e4a9c3d5f1a8b7e0003", "c4a4e4dd00014e4a9c3d5f1a8b7e0003"),
    ("Haha", preview / "easy_haha_2.png", "ShiftStep_1", "c4a4e4cc00014e4a9c3d5f1a8b7e0004", "c4a4e4dd00014e4a9c3d5f1a8b7e0004"),
    ("Actually", preview / "actually_go_0.png", "ShiftStep_2", "c4a4e4cc00014e4a9c3d5f1a8b7e0005", "c4a4e4dd00014e4a9c3d5f1a8b7e0005"),
    ("LetsGo", preview / "actually_go_1.png", "ShiftStep_3", "c4a4e4cc00014e4a9c3d5f1a8b7e0006", "c4a4e4dd00014e4a9c3d5f1a8b7e0006"),
]
TARGET = 14.0  # 笔画粗细对齐后的像素。六张图同一个值，只影响贴图清晰度。


def lum_at(px, x, y):
    r, g, b = px[x, y]
    return 0.299 * r + 0.587 * g + 0.114 * b


def groups_of(im, thresh=100):
    px = im.load()
    w, h = im.size
    x0, x1 = int(w * 0.06), int(w * 0.94)
    counts = []
    for y in range(h):
        hit = 0
        for x in range(x0, x1, 2):
            if lum_at(px, x, y) < thresh:
                hit += 1
        counts.append(hit)
    peak = max(counts) if counts else 1
    on = [c > max(3, peak * 0.12) for c in counts]
    raw = []
    start = None
    for y, flag in enumerate(on):
        if flag and start is None:
            start = y
        elif not flag and start is not None:
            raw.append((start, y))
            start = None
    if start is not None:
        raw.append((start, h))
    raw = [g for g in raw if g[1] - g[0] >= 4]
    if not raw:
        return []
    heights = sorted(b - a for a, b in raw)
    gap_limit = max(3, int(heights[len(heights) // 2] * 0.55))
    merged = [raw[0]]
    for a, b in raw[1:]:
        if a - merged[-1][1] <= gap_limit:
            merged[-1] = (merged[-1][0], b)
        else:
            merged.append((a, b))
    heights = sorted(b - a for a, b in merged)
    band = heights[len(heights) // 2]
    return [g for g in merged if g[1] - g[0] >= band * 0.45]


def letter_px(im):
    px = im.load()
    w, h = im.size
    runs = []
    for x in range(int(w * 0.12), int(w * 0.88), 3):
        y = 0
        while y < h:
            if lum_at(px, x, y) >= 100:
                y += 1
                continue
            y1 = y + 1
            while y1 < h and lum_at(px, x, y1) < 100:
                y1 += 1
            if y1 - y >= 6:
                runs.append(y1 - y)
            y = y1
    if not runs:
        return 36.0
    runs.sort()
    keep = runs[: max(1, int(len(runs) * 0.75))]
    return float(keep[len(keep) // 2])


def tight(im, band):
    px = im.load()
    w, h = im.size
    x0, x1 = int(w * 0.12), int(w * 0.88)
    row_hit = []
    for y in range(h):
        hit = 0
        for x in range(x0, x1, 2):
            if lum_at(px, x, y) < 96:
                hit += 1
        row_hit.append(hit)
    ys = [y for y, hit in enumerate(row_hit) if hit >= 8]
    if not ys:
        ys = [0, h - 1]
    # 行距以内的空隙仍算正文，大块空白丢掉
    gap = int(max(band * 4.0, 12))
    spans = []
    start = prev = ys[0]
    for y in ys[1:]:
        if y - prev > gap:
            spans.append((start, prev))
            start = y
        prev = y
    spans.append((start, prev))
    spans.sort(key=lambda s: s[1] - s[0], reverse=True)
    y0, y1 = spans[0]
    minx, maxx = w, 0
    for y in range(y0, y1 + 1):
        for x in range(w):
            if lum_at(px, x, y) >= 105:
                continue
            if x < minx:
                minx = x
            if x > maxx:
                maxx = x
    pad = int(max(6, band * 1.2))
    return im.crop((
        max(0, minx - pad),
        max(0, y0 - pad),
        min(w, maxx + pad + 1),
        min(h, y1 + pad + 1),
    ))


def qmul(a, b):
    ax, ay, az, aw = a
    bx, by, bz, bw = b
    return (
        aw * bx + ax * bw + ay * bz - az * by,
        aw * by - ax * bz + ay * bw + az * bx,
        aw * bz + ax * by - ay * bx + az * bw,
        aw * bw - ax * bx - ay * by - az * bz,
    )


def axis_angle(deg, x, y, z):
    half = math.radians(deg) * 0.5
    s = math.sin(half)
    return (x * s, y * s, z * s, math.cos(half))


def rotate(q, v):
    x, y, z, w = q
    qv = (v[0], v[1], v[2], 0.0)
    qc = (-x, -y, -z, w)
    return qmul(qmul(q, qv), qc)[:3]


# Unity Quaternion.Euler：先绕 Y，再绕 X，再绕 Z。这里 z=0。
# 字的上方朝路径前方 +Z，贴图正面朝上。
pitch = axis_angle(-90, 1, 0, 0)
yaw = axis_angle(180, 0, 1, 0)
quat = qmul(yaw, pitch)
qx, qy, qz, qw = quat
axis_x = rotate(quat, (1, 0, 0))
axis_y = rotate(quat, (0, 1, 0))
axis_z = rotate(quat, (0, 0, 1))
print("quat", [round(v, 5) for v in quat])
print("localX", [round(v, 3) for v in axis_x])
print("localY", [round(v, 3) for v in axis_y])
print("localZ", [round(v, 3) for v in axis_z])

made = []
for name, path, pad, tex_guid, mat_guid in pieces:
    im = Image.open(path).convert("RGB")
    band = letter_px(im)
    crop = tight(im, band)
    scale = TARGET / band
    sized = crop.resize((max(1, int(round(crop.width * scale))), max(1, int(round(crop.height * scale)))), Image.Resampling.LANCZOS)
    sized.save(preview / f"统一_{name}.png")
    sized = ImageOps.mirror(sized)
    made.append((name, pad, tex_guid, mat_guid, sized, sized.width / TARGET, sized.height / TARGET))
    print(name, "band", round(band, 1), "scale", round(scale, 3), "out", sized.size, "in lines", round(sized.width / TARGET, 2), "x", round(sized.height / TARGET, 2))

# 同一个字高（米）。最窄的薄片是 1.8 米，字不能超出它所在的那一块。
limits = {
    "StartPad": (5.0, 10.0),
    "LandPad": (4.0, 4.0),
    "ShiftStep_0": (1.8, 1.8),
    "ShiftStep_1": (1.8, 1.8),
    "ShiftStep_2": (1.8, 1.8),
    "ShiftStep_3": (1.8, 1.8),
}
letter_m = 1.0
for name, pad, lines_w, lines_h in [(m[0], m[1], m[5], m[6]) for m in made]:
    pw, pd = limits[pad]
    letter_m = min(letter_m, (pw * 0.92) / lines_w, (pd * 0.92) / lines_h)
print("letter metres", round(letter_m, 4))

tex_dir.mkdir(parents=True, exist_ok=True)
meta_template = meta_src
for name, pad, tex_guid, mat_guid, image, lines_w, lines_h in made:
    png = tex_dir / f"{name}.png"
    image.save(png)
    meta = re.sub(r"guid: [0-9a-f]+", "guid: " + tex_guid, meta_template, count=1)
    (tex_dir / f"{name}.png.meta").write_text(meta, encoding="utf-8")
    mat = paper.replace("m_Name: Level4Paper", f"m_Name: Level4{name}")
    mat = mat.replace("{r: 0.96, g: 0.93, b: 0.86, a: 1}", "{r: 1, g: 1, b: 1, a: 1}")
    tex_ref = f"m_Texture: {{fileID: 2800000, guid: {tex_guid}, type: 3}}"
    mat = mat.replace(
        "    - _BaseMap:\n        m_Texture: {fileID: 0}",
        "    - _BaseMap:\n        " + tex_ref,
        1,
    )
    mat = mat.replace(
        "    - _MainTex:\n        m_Texture: {fileID: 0}",
        "    - _MainTex:\n        " + tex_ref,
        1,
    )
    (mat_dir / f"Level4{name}.mat").write_text(mat, encoding="utf-8")
    (mat_dir / f"Level4{name}.mat.meta").write_text(
        "fileFormatVersion: 2\n"
        f"guid: {mat_guid}\n"
        "NativeFormatImporter:\n"
        "  externalObjects: {}\n"
        "  mainObjectFileID: 2100000\n"
        "  userData: \n"
        "  assetBundleName: \n"
        "  assetBundleVariant: \n",
        encoding="utf-8",
    )

# 贴进场景。字的宽沿父物体 X，高沿父物体 Z。
text = scene_path.read_text(encoding="utf-8")
parts = text.split("\n--- ")
header, docs = parts[0], parts[1:]


def drop_note(doc):
    if re.search(r"\n  m_Name: Note\s*$", doc, re.M):
        return True
    head = doc.splitlines()[0]
    if "&" not in head:
        return False
    found_id = re.search(r"&(\d+)", head)
    if found_id is None:
        return False
    fid = int(found_id.group(1))
    return 784100000 <= fid < 784200000


docs = [doc for doc in docs if not drop_note(doc)]
cleaned = []
for doc in docs:
    doc = re.sub(r"\n  - \{fileID: 7841\d+\}", "", doc)
    doc = re.sub(r"  m_Children:\n(?!  - )", "  m_Children: []\n", doc)
    cleaned.append(doc)
docs = cleaned


def header_id(doc):
    return doc.splitlines()[0].split("&", 1)[1].strip()


go_name = {}
tf_of = {}
scale_of = {}
for doc in docs:
    if doc.startswith("!u!1 &"):
        go_name[header_id(doc)] = re.search(r"\n  m_Name: (.+)", doc).group(1).strip()
    elif doc.startswith("!u!4 &"):
        found = re.search(r"m_GameObject: \{fileID: (\d+)\}", doc)
        if found is None:
            continue
        go = found.group(1)
        tf_of[go] = header_id(doc)
        scale_of[header_id(doc)] = re.search(r"m_LocalScale: \{x: ([-\d.]+), y: ([-\d.]+), z: ([-\d.]+)\}", doc).groups()

name_tf = {}
for go, name in go_name.items():
    if go in tf_of:
        name_tf[name] = tf_of[go]

# local Y of the quad maps to parent Z (see printed axes). local X maps to parent -X, size uses abs.
extra = []
for index, (name, pad, tex_guid, mat_guid, image, lines_w, lines_h) in enumerate(made):
    father = name_tf[pad]
    sx, sy, sz = [float(v) for v in scale_of[father]]
    world_w = lines_w * letter_m
    world_d = lines_h * letter_m
    # localScale.x * parent.sx = world width, localScale.y * parent.sz = world depth
    lsx = world_w / sx
    lsy = world_d / sz
    base = 784100000 + index * 4
    go, tf, mesh, rend = (str(base + i) for i in range(4))
    block = f"""!u!1 &{go}
GameObject:
  m_ObjectHideFlags: 0
  m_CorrespondingSourceObject: {{fileID: 0}}
  m_PrefabInstance: {{fileID: 0}}
  m_PrefabAsset: {{fileID: 0}}
  serializedVersion: 6
  m_Component:
  - component: {{fileID: {tf}}}
  - component: {{fileID: {mesh}}}
  - component: {{fileID: {rend}}}
  m_Layer: 0
  m_Name: Note
  m_TagString: Untagged
  m_Icon: {{fileID: 0}}
  m_NavMeshLayer: 0
  m_StaticEditorFlags: 0
  m_IsActive: 1
--- !u!4 &{tf}
Transform:
  m_ObjectHideFlags: 0
  m_CorrespondingSourceObject: {{fileID: 0}}
  m_PrefabInstance: {{fileID: 0}}
  m_PrefabAsset: {{fileID: 0}}
  m_GameObject: {{fileID: {go}}}
  serializedVersion: 2
  m_LocalRotation: {{x: {qx:.6f}, y: {qy:.6f}, z: {qz:.6f}, w: {qw:.6f}}}
  m_LocalPosition: {{x: 0, y: 0.55, z: 0}}
  m_LocalScale: {{x: {lsx:.6f}, y: {lsy:.6f}, z: 1}}
  m_ConstrainProportionsScale: 0
  m_Children: []
  m_Father: {{fileID: {father}}}
  m_LocalEulerAnglesHint: {{x: -90, y: 180, z: 0}}
--- !u!33 &{mesh}
MeshFilter:
  m_ObjectHideFlags: 0
  m_CorrespondingSourceObject: {{fileID: 0}}
  m_PrefabInstance: {{fileID: 0}}
  m_PrefabAsset: {{fileID: 0}}
  m_GameObject: {{fileID: {go}}}
  m_Mesh: {{fileID: 10210, guid: 0000000000000000e000000000000000, type: 0}}
--- !u!23 &{rend}
MeshRenderer:
  m_ObjectHideFlags: 0
  m_CorrespondingSourceObject: {{fileID: 0}}
  m_PrefabInstance: {{fileID: 0}}
  m_PrefabAsset: {{fileID: 0}}
  m_GameObject: {{fileID: {go}}}
  m_Enabled: 1
  m_CastShadows: 0
  m_ReceiveShadows: 0
  m_DynamicOccludee: 1
  m_StaticShadowCaster: 0
  m_MotionVectors: 1
  m_LightProbeUsage: 0
  m_ReflectionProbeUsage: 0
  m_RayTracingMode: 2
  m_RayTraceProcedural: 0
  m_RenderingLayerMask: 1
  m_RendererPriority: 0
  m_Materials:
  - {{fileID: 2100000, guid: {mat_guid}, type: 2}}
  m_StaticBatchInfo:
    firstSubMesh: 0
    subMeshCount: 0
  m_StaticBatchRoot: {{fileID: 0}}
  m_ProbeAnchor: {{fileID: 0}}
  m_LightProbeVolumeOverride: {{fileID: 0}}
  m_ScaleInLightmap: 1
  m_ReceiveGI: 1
  m_PreserveUVs: 1
  m_IgnoreNormalsForChartDetection: 0
  m_ImportantGI: 0
  m_StitchLightmapSeams: 1
  m_SelectedEditorRenderState: 3
  m_MinimumChartSize: 4
  m_AutoUVMaxDistance: 0.5
  m_AutoUVMaxAngle: 89
  m_LightmapParameters: {{fileID: 0}}
  m_SortingLayerID: 0
  m_SortingLayer: 0
  m_SortingOrder: 0
  m_AdditionalVertexStreams: {{fileID: 0}}"""
    extra.append(block)
    print(pad, "world", round(world_w, 3), "x", round(world_d, 3), "parent", round(sx, 3), round(sy, 3), round(sz, 3))

    def add_child(doc, fid=father, child=tf):
        if not doc.startswith("!u!4 &" + fid + "\n") and not doc.startswith("!u!4 &" + fid + "\r"):
            if header_id(doc) != fid or not doc.startswith("!u!4"):
                return doc
        if "m_Children: []" in doc:
            return doc.replace("  m_Children: []", "  m_Children:\n  - {fileID: " + child + "}", 1)
        return doc.replace("  m_Children:\n", "  m_Children:\n  - {fileID: " + child + "}\n", 1)

    docs = [add_child(doc) for doc in docs]

scene_path.write_text(header + "\n--- " + "\n--- ".join(docs + extra), encoding="utf-8")
print("scene notes", len(extra))
