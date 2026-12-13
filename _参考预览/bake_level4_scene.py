# -*- coding: utf-8 -*-
"""把关卡 4 开局时代码改出来的样子写进场景。"""
import re
from pathlib import Path

root = Path(r"E:\ZhangYunhao_Project04")
scene_path = root / "Assets" / "Game" / "Scenes" / "Level4.unity"
mat_dir = root / "Assets" / "Game" / "Materials"
engraved = root / "Assets" / "Game" / "Resources" / "Keyboard" / "Engraved"

PAPER = "c4a4e4aa00014e4a9c3d5f1a8b7e6d01"
FORMALIN = "c4a4e4aa00014e4a9c3d5f1a8b7e6d02"
GLASS = "c4a4e4aa00014e4a9c3d5f1a8b7e6d03"
CURSOR = "c4a4e4aa00014e4a9c3d5f1a8b7e6d04"
SMOKE = "c4a4e4aa00014e4a9c3d5f1a8b7e6d05"
INNER_GO = "781000001"
INNER_TF = "781000002"

TOP = list("QWERTYUIOP")
HOME = list("ASDFGHJKL")
BOTTOM = list("ZXCVBNM")
PAPER_NAMES = [
    "StartPad", "LandPad",
    "ShiftStep_0", "ShiftStep_1", "ShiftStep_2", "ShiftStep_3",
    "BlinkLedge", "BlinkTop", "FlyPad",
]
SHELLS = ["InnerFloor", "InnerWall_N", "InnerWall_S", "InnerWall_W", "InnerWall_E"]
HIDE = ["Hazard_0", "Hazard_1", "Hazard_2", "Hazard_3", "InnerView"]


def num(value):
    text = f"{value:.4f}".rstrip("0").rstrip(".")
    return "0" if text in ("", "-0") else text


def vec(value):
    return "{x: %s, y: %s, z: %s}" % tuple(num(v) for v in value)


def parse_vec(text):
    found = re.search(r"x: ([-\d.]+), y: ([-\d.]+), z: ([-\d.]+)", text)
    return tuple(float(part) for part in found.groups())


def meta(guid):
    return (
        "fileFormatVersion: 2\n"
        f"guid: {guid}\n"
        "NativeFormatImporter:\n"
        "  externalObjects: {}\n"
        "  mainObjectFileID: 2100000\n"
        "  userData: \n"
        "  assetBundleName: \n"
        "  assetBundleVariant: \n"
    )


def write_materials():
    paper = (mat_dir / "Level4Path.mat").read_text(encoding="utf-8")
    paper = paper.replace("m_Name: Level4Path", "m_Name: Level4Paper")
    paper = paper.replace("  - _Smoothness: 0.2\n", "  - _Smoothness: 0.15\n")
    paper = paper.replace("  - _Cull: 2\n", "  - _Cull: 0\n")
    paper = paper.replace("{r: 0.55, g: 0.52, b: 0.46, a: 1}", "{r: 0.96, g: 0.93, b: 0.86, a: 1}")
    paper = paper.replace("{r: 0.54999995, g: 0.52, b: 0.45999992, a: 1}", "{r: 0.96, g: 0.93, b: 0.86, a: 1}")
    (mat_dir / "Level4Paper.mat").write_text(paper, encoding="utf-8")
    (mat_dir / "Level4Paper.mat.meta").write_text(meta(PAPER), encoding="utf-8")

    glass = (mat_dir / "Player" / "FishbowlGlass.mat").read_text(encoding="utf-8")

    def tint(name, guid, color, smooth, cull):
        text = glass.replace("m_Name: FishbowlGlass", f"m_Name: {name}")
        text = text.replace("  - _Smoothness: 0.9\n", f"  - _Smoothness: {smooth}\n")
        text = text.replace("  - _Cull: 2\n", f"  - _Cull: {cull}\n")
        text = text.replace("{r: 0.95, g: 0.97, b: 0.98, a: 0.15}", color)
        text = text.replace("{r: 0.95, g: 0.96999997, b: 0.97999996, a: 0.15}", color)
        (mat_dir / f"{name}.mat").write_text(text, encoding="utf-8")
        (mat_dir / f"{name}.mat.meta").write_text(meta(guid), encoding="utf-8")

    tint("Level4Formalin", FORMALIN, "{r: 0.95, g: 0.55, b: 0.12, a: 0.55}", "0.65", "2")
    tint("Level4KeyGlass", GLASS, "{r: 0.93, g: 0.72, b: 0.28, a: 0.38}", "0.88", "2")
    tint("Level4Cursor", CURSOR, "{r: 0.98, g: 0.78, b: 0.2, a: 0.85}", "0.7", "2")

    smoke = (mat_dir / "Firefly.mat").read_text(encoding="utf-8")
    smoke = smoke.replace("m_Name: Firefly", "m_Name: Level4Smoke")
    smoke = smoke.replace("  - _Blend: 2\n", "  - _Blend: 0\n")
    smoke = smoke.replace("  - _DstBlend: 1\n", "  - _DstBlend: 10\n")
    (mat_dir / "Level4Smoke.mat").write_text(smoke, encoding="utf-8")
    (mat_dir / "Level4Smoke.mat.meta").write_text(meta(SMOKE), encoding="utf-8")

    letters = {}
    for path in engraved.glob("*.png.meta"):
        guid = re.search(r"guid: ([0-9a-f]+)", path.read_text(encoding="utf-8")).group(1)
        letter = path.name.split(".")[0]
        ink = glass.replace("m_Name: FishbowlGlass", f"m_Name: Engrave{letter}")
        ink = ink.replace("  - _Smoothness: 0.9\n", "  - _Smoothness: 0.2\n")
        ink = ink.replace("  - _Cull: 2\n", "  - _Cull: 0\n")
        ink = ink.replace("{r: 0.95, g: 0.97, b: 0.98, a: 0.15}", "{r: 1, g: 1, b: 1, a: 1}")
        ink = ink.replace("{r: 0.95, g: 0.96999997, b: 0.97999996, a: 0.15}", "{r: 1, g: 1, b: 1, a: 1}")
        blank = "m_Texture: {fileID: 0}"
        tex = f"m_Texture: {{fileID: 2800000, guid: {guid}, type: 3}}"
        ink = ink.replace(blank, tex)
        file_guid = f"c4a4e4bb{ord(letter):04x}4e4a9c3d5f1a8b7e6d00"
        (mat_dir / f"Engrave{letter}.mat").write_text(ink, encoding="utf-8")
        (mat_dir / f"Engrave{letter}.mat.meta").write_text(meta(file_guid), encoding="utf-8")
        letters[letter] = file_guid
    return letters


def split_scene(text):
    parts = text.split("\n--- ")
    return parts[0], parts[1:]


def join_scene(header, docs):
    return header + "\n--- " + "\n--- ".join(docs)


def doc_name(doc):
    match = re.search(r"\n  m_Name: (.+)", doc)
    return match.group(1).strip() if match else None


def doc_go(doc):
    match = re.search(r"\n  m_GameObject: \{fileID: (\d+)\}", doc)
    return match.group(1) if match else None


def header_id(doc):
    return doc.splitlines()[0].split("&", 1)[1].strip()


def set_line(doc, prefix, value):
    lines = []
    for line in doc.splitlines():
        if line.startswith(prefix):
            lines.append(prefix + value)
        else:
            lines.append(line)
    return "\n".join(lines) + ("\n" if doc.endswith("\n") else "")


def set_children(doc, ids):
    lines = doc.splitlines()
    out = []
    index = 0
    while index < len(lines):
        if lines[index] == "  m_Children: []":
            out.append("  m_Children:")
            for fid in ids:
                out.append(f"  - {{fileID: {fid}}}")
            index += 1
            continue
        if lines[index] == "  m_Children:":
            out.append("  m_Children:")
            for fid in ids:
                out.append(f"  - {{fileID: {fid}}}")
            index += 1
            while index < len(lines) and lines[index].startswith("  - {fileID:"):
                index += 1
            continue
        out.append(lines[index])
        index += 1
    return "\n".join(out) + ("\n" if doc.endswith("\n") else "")


def grid():
    placed = {}
    def put(letters, row, width):
        for index, letter in enumerate(letters):
            center = index + (width - 1) * 0.5
            placed["Key_" + letter] = (-30 + center * 6, -6, 40 + row * 6 - 52)
    put(TOP, 4, 1)
    put(HOME, 3, 1)
    put(BOTTOM, 2, 1)
    placed["Key_Space"] = (0, -6, 40 - 52)
    return placed


def engraving_yaml(index, letter, father, guid):
    base = 782000000 + index * 4
    go, tf, mesh, rend = (str(base + i) for i in range(4))
    text = f"""!u!1 &{go}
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
  m_Name: Engraving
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
  m_LocalRotation: {{x: -0.70710677, y: 0, z: 0, w: 0.70710677}}
  m_LocalPosition: {{x: 0, y: 0.52, z: 0}}
  m_LocalScale: {{x: 0.72, y: 0.72, z: 0.72}}
  m_ConstrainProportionsScale: 0
  m_Children: []
  m_Father: {{fileID: {father}}}
  m_LocalEulerAnglesHint: {{x: -90, y: 0, z: 0}}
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
  - {{fileID: 2100000, guid: {guid}, type: 2}}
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
  m_AdditionalVertexStreams: {{fileID: 0}}
"""
    return tf, text.strip("\n")


def smoke_docs(inner_tf):
    level1 = (root / "Assets" / "Game" / "Scenes" / "Level1.unity").read_text(encoding="utf-8")
    _, docs = split_scene(level1)
    source = None
    for doc in docs:
        if doc_name(doc) == "Fireflies":
            source = doc
            break
    ids = re.findall(r"component: \{fileID: (\d+)\}", source)
    wanted = set(ids)
    go = re.search(r"!u!1 &(\d+)", source).group(1)
    picked = [source]
    for doc in docs:
        head = doc.splitlines()[0]
        if "&" not in head:
            continue
        if head.split("&", 1)[1].strip() in wanted:
            picked.append(doc)
    blob = "\n--- ".join(picked)
    blob = blob.replace(go, "783000001")
    for index, fid in enumerate(ids):
        blob = blob.replace(fid, str(783000002 + index))
    blob = blob.replace("m_Name: Fireflies", "m_Name: FormalinSmoke")
    blob = blob.replace("{fileID: 910000112}", "{fileID: " + inner_tf + "}")
    blob = blob.replace("{x: 0, y: 1.375, z: 0}", "{x: 0, y: 0, z: 0}")
    blob = blob.replace("  lengthInSec: 4\n", "  lengthInSec: 9\n", 1)
    blob = blob.replace(
        "    startLifetime:\n      serializedVersion: 2\n      minMaxState: 0\n      scalar: 4\n",
        "    startLifetime:\n      serializedVersion: 2\n      minMaxState: 0\n      scalar: 9\n",
        1,
    )
    blob = blob.replace(
        "    startSpeed:\n      serializedVersion: 2\n      minMaxState: 0\n      scalar: 0.08\n",
        "    startSpeed:\n      serializedVersion: 2\n      minMaxState: 0\n      scalar: 0.2\n",
        1,
    )
    blob = blob.replace(
        "    startSize:\n      serializedVersion: 2\n      minMaxState: 3\n      scalar: 0.22\n",
        "    startSize:\n      serializedVersion: 2\n      minMaxState: 0\n      scalar: 8\n",
        1,
    )
    blob = blob.replace(
        "    startColor:\n      serializedVersion: 2\n      minMaxState: 2\n      minColor: {r: 4, g: 3.4, b: 0.8, a: 1}\n      maxColor: {r: 2, g: 4, b: 0.7, a: 1}",
        "    startColor:\n      serializedVersion: 2\n      minMaxState: 0\n      minColor: {r: 0.96, g: 0.72, b: 0.22, a: 0.18}\n      maxColor: {r: 0.96, g: 0.72, b: 0.22, a: 0.18}",
        1,
    )
    blob = blob.replace(
        "    rateOverTime:\n      serializedVersion: 2\n      minMaxState: 0\n      scalar: 100\n",
        "    rateOverTime:\n      serializedVersion: 2\n      minMaxState: 0\n      scalar: 6\n",
        1,
    )
    blob = blob.replace("    maxNumParticles: 400\n", "    maxNumParticles: 60\n", 1)
    blob = blob.replace("    m_Scale: {x: 1, y: 1.25, z: 1}", "    m_Scale: {x: 70, y: 16, z: 36}", 1)
    blob = blob.replace("guid: a2fba4356e24f9c4e97805fdde1d9c52", "guid: " + SMOKE)
    return "783000002", blob


def main():
    letters = write_materials()
    places = grid()
    header, docs = split_scene(scene_path.read_text(encoding="utf-8"))
    go_name = {}
    tf_of_go = {}
    name_of_tf = {}
    for doc in docs:
        if doc.startswith("!u!1 &"):
            go_name[header_id(doc)] = doc_name(doc)
        elif doc.startswith("!u!4 &"):
            tf_of_go[doc_go(doc)] = header_id(doc)
            name_of_tf[header_id(doc)] = None
    for go, name in go_name.items():
        if go in tf_of_go:
            name_of_tf[tf_of_go[go]] = name

    children = {}
    for doc in docs:
        if not doc.startswith("!u!4 &"):
            continue
        fid = header_id(doc)
        match = re.search(r"\n  m_Father: \{fileID: (\d+)\}", doc)
        if match and match.group(1) != "0":
            children.setdefault(match.group(1), []).append(fid)

    material_for = {name: PAPER for name in PAPER_NAMES}
    for name in SHELLS:
        material_for[name] = FORMALIN
    for name in places:
        material_for[name] = GLASS
    material_for["InnerCube"] = CURSOR

    extra = []
    engrave_tf = {}
    index = 0
    for letter in TOP + HOME + BOTTOM:
        key = "Key_" + letter
        father = None
        for tf, name in name_of_tf.items():
            if name == key:
                father = tf
        engrave_id, block = engraving_yaml(index, letter, father, letters[letter])
        engrave_tf[key] = engrave_id
        extra.append(block)
        index += 1

    smoke_tf, smoke = smoke_docs(INNER_TF)
    extra.append(smoke)

    inner_child_ids = []
    order = SHELLS + [f"Key_{letter}" for letter in TOP + HOME + BOTTOM] + ["Key_Space", "InnerCube"] + HIDE
    for name in order:
        for tf, found in name_of_tf.items():
            if found == name:
                inner_child_ids.append(tf)
    inner_child_ids.append(smoke_tf)

    new_docs = []
    for doc in docs:
        if doc.startswith("!u!1 &"):
            name = doc_name(doc)
            if name in ("Letter",) or name in HIDE:
                doc = set_line(doc, "  m_IsActive: ", "0")
            new_docs.append(doc)
            continue
        if doc.startswith("!u!4 &"):
            fid = header_id(doc)
            name = name_of_tf.get(fid)
            if name in PAPER_NAMES:
                pos = parse_vec(re.search(r"\n  m_LocalPosition: (.+)", doc).group(1))
                scale = parse_vec(re.search(r"\n  m_LocalScale: (.+)", doc).group(1))
                top = pos[1] + scale[1] * 0.5
                doc = set_line(doc, "  m_LocalPosition: ", vec((pos[0], top - 0.01, pos[2])))
                doc = set_line(doc, "  m_LocalScale: ", vec((scale[0], 0.02, scale[2])))
            elif name in places:
                doc = set_line(doc, "  m_LocalPosition: ", vec(places[name]))
                doc = set_line(doc, "  m_Father: ", "{fileID: " + INNER_TF + "}")
                kept = children.get(fid, [])
                doc = set_children(doc, kept + [engrave_tf[name]] if name in engrave_tf else kept)
            elif name == "InnerCube":
                doc = set_line(doc, "  m_LocalPosition: ", vec((18, -3.3, 6)))
                doc = set_line(doc, "  m_Father: ", "{fileID: " + INNER_TF + "}")
            elif name in SHELLS or name in HIDE:
                pos = parse_vec(re.search(r"\n  m_LocalPosition: (.+)", doc).group(1))
                doc = set_line(doc, "  m_LocalPosition: ", vec((pos[0], pos[1] - 12, pos[2] - 52)))
                doc = set_line(doc, "  m_Father: ", "{fileID: " + INNER_TF + "}")
            elif name == "Level4":
                paper_ids = [tf for tf, found in name_of_tf.items() if found in PAPER_NAMES]
                paper_ids.sort(key=lambda tf: PAPER_NAMES.index(name_of_tf[tf]))
                doc = set_children(doc, paper_ids + [INNER_TF])
            new_docs.append(doc)
            continue
        if doc.startswith("!u!23 &"):
            go = doc_go(doc)
            name = go_name.get(go)
            if name in material_for:
                doc = re.sub(
                    r"guid: [0-9a-f]{32}",
                    "guid: " + material_for[name],
                    doc,
                    count=1,
                )
            new_docs.append(doc)
            continue
        new_docs.append(doc)

    child_lines = "\n".join(f"  - {{fileID: {fid}}}" for fid in inner_child_ids)
    inner = f"""!u!1 &{INNER_GO}
GameObject:
  m_ObjectHideFlags: 0
  m_CorrespondingSourceObject: {{fileID: 0}}
  m_PrefabInstance: {{fileID: 0}}
  m_PrefabAsset: {{fileID: 0}}
  serializedVersion: 6
  m_Component:
  - component: {{fileID: {INNER_TF}}}
  m_Layer: 0
  m_Name: InnerWorld
  m_TagString: Untagged
  m_Icon: {{fileID: 0}}
  m_NavMeshLayer: 0
  m_StaticEditorFlags: 0
  m_IsActive: 1
--- !u!4 &{INNER_TF}
Transform:
  m_ObjectHideFlags: 0
  m_CorrespondingSourceObject: {{fileID: 0}}
  m_PrefabInstance: {{fileID: 0}}
  m_PrefabAsset: {{fileID: 0}}
  m_GameObject: {{fileID: {INNER_GO}}}
  serializedVersion: 2
  m_LocalRotation: {{x: 0, y: 0, z: 0, w: 1}}
  m_LocalPosition: {{x: 4000, y: 12, z: 52}}
  m_LocalScale: {{x: 1, y: 1, z: 1}}
  m_ConstrainProportionsScale: 0
  m_Children:
{child_lines}
  m_Father: {{fileID: 780000342}}
  m_LocalEulerAnglesHint: {{x: 0, y: 0, z: 0}}"""
    new_docs.append(inner)
    new_docs.extend(extra)
    scene_path.write_text(join_scene(header, new_docs), encoding="utf-8")
    print("scene objects", len(new_docs), "engravings", len(engrave_tf), "letters", len(letters))


if __name__ == "__main__":
    main()
