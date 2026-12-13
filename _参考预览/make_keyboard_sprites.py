# -*- coding: utf-8 -*-
"""Cut the two sketches into keyboard sprites and a layout preview."""
import uuid
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SRC = Path(r"E:\ZhangYunhao_Project04\_参考预览\1795331678398.png")
FRAME_SRC = Path(r"E:\ZhangYunhao_Project04\_参考预览\1795331723505.png")
OUT = Path(r"E:\ZhangYunhao_Project04\Assets\Game\Resources\Keyboard")
PREVIEW = Path(r"E:\ZhangYunhao_Project04\_参考预览\键盘界面.png")
MARKS_BOX = (1100, 100, 1900, 520)


def ink(im):
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, _a = px[x, y]
            lum = (r + g + b) / 3
            if lum > 236:
                px[x, y] = (0, 0, 0, 0)
            else:
                strength = int(min(255, (236 - lum) * 3.4))
                px[x, y] = (r, g, b, strength)
    box = im.getbbox()
    if box is None:
        return im
    pad = 10
    box = (
        max(0, box[0] - pad),
        max(0, box[1] - pad),
        min(w, box[2] + pad),
        min(h, box[3] + pad),
    )
    return im.crop(box)


def meta(path):
    guid = uuid.uuid4().hex
    sid = uuid.uuid4().hex
    path.with_suffix(path.suffix + ".meta").write_text(
        f"""fileFormatVersion: 2
guid: {guid}
TextureImporter:
  internalIDToNameTable: []
  externalObjects: {{}}
  serializedVersion: 13
  mipmaps:
    mipMapMode: 0
    enableMipMap: 0
    sRGBTexture: 1
    linearTexture: 0
    fadeOut: 0
    borderMipMap: 0
    mipMapsPreserveCoverage: 0
    alphaTestReferenceValue: 0.5
    mipMapFadeDistanceStart: 1
    mipMapFadeDistanceEnd: 3
  bumpmap:
    convertToNormalMap: 0
    externalNormalMap: 0
    heightScale: 0.25
    normalMapFilter: 0
    flipGreenChannel: 0
  isReadable: 0
  streamingMipmaps: 0
  streamingMipmapsPriority: 0
  vTOnly: 0
  ignoreMipmapLimit: 0
  grayScaleToAlpha: 0
  generateCubemap: 6
  cubemapConvolution: 0
  seamlessCubemap: 0
  textureFormat: 1
  maxTextureSize: 2048
  textureSettings:
    serializedVersion: 2
    filterMode: 1
    aniso: 1
    mipBias: 0
    wrapU: 1
    wrapV: 1
    wrapW: 1
  nPOTScale: 0
  lightmap: 0
  compressionQuality: 50
  spriteMode: 1
  spriteExtrude: 1
  spriteMeshType: 1
  alignment: 0
  spritePivot: {{x: 0.5, y: 0.5}}
  spritePixelsToUnits: 100
  spriteBorder: {{x: 0, y: 0, z: 0, w: 0}}
  spriteGenerateFallbackPhysicsShape: 1
  alphaUsage: 1
  alphaIsTransparency: 1
  spriteTessellationDetail: -1
  textureType: 8
  textureShape: 1
  singleChannelComponent: 0
  flipbookRows: 1
  flipbookColumns: 1
  maxTextureSizeSet: 0
  compressionQualitySet: 0
  textureFormatSet: 0
  ignorePngGamma: 0
  applyGammaDecoding: 0
  swizzle: 50462976
  cookieLightType: 0
  platformSettings:
  - serializedVersion: 3
    buildTarget: DefaultTexturePlatform
    maxTextureSize: 2048
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 1
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    ignorePlatformSupport: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
  - serializedVersion: 3
    buildTarget: Standalone
    maxTextureSize: 2048
    resizeAlgorithm: 0
    textureFormat: -1
    textureCompression: 1
    compressionQuality: 50
    crunchedCompression: 0
    allowsAlphaSplitting: 0
    overridden: 0
    ignorePlatformSupport: 0
    androidETC2FallbackOverride: 0
    forceMaximumCompressionQuality_BC6H_BC7: 0
  spriteSheet:
    serializedVersion: 2
    sprites: []
    outline: []
    physicsShape: []
    bones: []
    spriteID: {sid}
    internalID: 0
    vertices: []
    indices: 
    edges: []
    weights: []
    secondaryTextures: []
    nameFileIdTable: {{}}
  mipmapLimitGroupName: 
  pSDRemoveMatte: 0
  userData: 
  assetBundleName: 
  assetBundleVariant: 
""",
        encoding="utf-8",
    )


def save(im, name):
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / name
    im.save(path)
    meta(path)
    print(name, im.size)


def main():
    sheet = Image.open(SRC).convert("RGBA")
    marks = sheet.crop(MARKS_BOX)
    pieces = {
        "Heart.png": sheet.crop((280, 90, 520, 360)),
        "Key.png": sheet.crop((680, 290, 980, 520)),
        "Eye.png": marks.crop((400, 200, 600, 310)),
        "Up.png": marks.crop((20, 8, 145, 205)),
        "Down.png": marks.crop((148, 8, 230, 220)),
        "Left.png": marks.crop((250, 35, 470, 145)),
        "Right.png": marks.crop((500, 70, 760, 175)),
        "Jump.png": marks.crop((70, 215, 250, 360)),
        "Frame.png": Image.open(FRAME_SRC).convert("RGBA"),
    }
    sprites = {}
    for name, im in pieces.items():
        cleaned = ink(im)
        sprites[name] = cleaned
        save(cleaned, name)
    preview(sprites)


def preview(sprites):
    pitch, key_w, key_h = 100, 90, 70
    panel = (1240, 640)

    def center(i, shift):
        return (i - 4.5) * pitch + shift

    rows = {
        "QWERTYUIOP": (132, 0),
        "ASDFGHJKL": (44, key_w * 0.25),
        "ZXCVBNM": (-44, key_w * 0.75),
    }
    icons = {
        "W": "Up.png",
        "A": "Left.png",
        "S": "Down.png",
        "D": "Right.png",
        "L": "Eye.png",
        "B": "Heart.png",
    }
    paper = Image.new("RGBA", panel, (247, 245, 237, 245))
    frame = sprites["Frame.png"].resize(panel, Image.Resampling.LANCZOS)
    paper.alpha_composite(frame)
    draw = ImageDraw.Draw(paper)
    try:
        font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 28)
        small = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 22)
    except OSError:
        font = ImageFont.load_default()
        small = font
    ox, oy = panel[0] / 2, panel[1] / 2

    def paste_key(cx, cy, width, letter, icon_name, mark):
        key = sprites["Key.png"].resize((int(width), key_h), Image.Resampling.LANCZOS)
        x = int(ox + cx - width / 2)
        y = int(oy - cy - key_h / 2)
        paper.alpha_composite(key, (x, y))
        if icon_name:
            icon = sprites[icon_name]
            box = (width - 22, key_h - 16)
            scale = min(box[0] / icon.width, box[1] / icon.height)
            iw, ih = max(1, int(icon.width * scale)), max(1, int(icon.height * scale))
            resized = icon.resize((iw, ih), Image.Resampling.LANCZOS)
            paper.alpha_composite(resized, (x + (int(width) - iw) // 2, y + (key_h - ih) // 2))
        else:
            bbox = draw.textbbox((0, 0), letter, font=font)
            tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
            draw.text((x + (width - tw) / 2, y + (key_h - th) / 2 - 2), letter, fill=(30, 26, 22, 255), font=font)
        if mark:
            draw.rectangle((x + width - 22, y + 6, x + width - 8, y + 20), fill=(242, 199, 38, 255))

    for letters, (row_y, shift) in rows.items():
        for i, letter in enumerate(letters):
            paste_key(center(i, shift), row_y, key_w, letter, icons.get(letter), letter == "L")
    paste_key(0, -148, pitch * 4 + key_w, "", "Jump.png", False)
    note = "小方块手里是空的"
    bbox = draw.textbbox((0, 0), note, font=small)
    tw = bbox[2] - bbox[0]
    draw.text(((panel[0] - tw) / 2, panel[1] - 48), note, fill=(30, 26, 22, 255), font=small)
    paper.convert("RGB").save(PREVIEW)
    print("preview", PREVIEW)


if __name__ == "__main__":
    main()
