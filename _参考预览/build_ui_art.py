# -*- coding: utf-8 -*-
import uuid
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r"E:\ZhangYunhao_Project04")
LETTERS = Image.open(ROOT / "_参考预览" / "字母带.png").convert("RGBA")
NEW = Image.open(ROOT / "_参考预览" / "1795333801657.png").convert("RGBA")
ICONS = Image.open(ROOT / "_参考预览" / "新图切片" / "icons.png").convert("RGBA")
KEY_DIR = ROOT / "Assets" / "Game" / "Resources" / "Keyboard"
LETTER_DIR = KEY_DIR / "Letters"
DIALOGUE_DIR = ROOT / "Assets" / "Game" / "Resources" / "Dialogue"

BOXES = {
    "Q": (30, 18, 185, 210),
    "W": (190, 18, 445, 210),
    "E": (440, 18, 610, 210),
    "R": (605, 18, 790, 210),
    "T": (785, 8, 950, 210),
    "Y": (930, 8, 1140, 215),
    "U": (1125, 18, 1335, 215),
    "I": (1325, 12, 1455, 215),
    "O": (1455, 12, 1615, 215),
    "P": (1605, 8, 1795, 215),
    "A": (15, 220, 165, 390),
    "S": (165, 205, 355, 430),
    "D": (345, 200, 515, 425),
    "F": (505, 200, 705, 415),
    "G": (710, 245, 900, 420),
    "H": (915, 225, 1070, 400),
    "J": (1105, 230, 1280, 435),
    "K": (1260, 205, 1475, 420),
    "L": (1465, 210, 1635, 410),
    "Z": (1605, 235, 1805, 415),
    "X": (15, 405, 165, 570),
    "C": (155, 405, 355, 570),
    "V": (345, 405, 555, 570),
    "B": (530, 400, 745, 570),
    "N": (725, 395, 935, 570),
    "M": (900, 445, 1160, 575),
}


def ink(im, pad=8):
    im = im.convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            r, g, b, _a = px[x, y]
            lum = (r + g + b) / 3
            if lum > 232:
                px[x, y] = (0, 0, 0, 0)
            else:
                px[x, y] = (r, g, b, int(min(255, (232 - lum) * 3.6)))
    box = im.getbbox()
    if box is None:
        return im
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


def save_new(im, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path)
    if not path.with_suffix(path.suffix + ".meta").exists():
        meta(path)
    print(path.name, im.size)


def main():
    LETTER_DIR.mkdir(parents=True, exist_ok=True)
    glyphs = {}
    for name, box in BOXES.items():
        glyph = ink(LETTERS.crop(box), 6)
        glyphs[name] = glyph
        save_new(glyph, LETTER_DIR / f"{name}.png")
    sheet = Image.new("RGB", (14 * 90, 2 * 90), (255, 255, 255))
    order = list("QWERTYUIOPASDFGHJKLZXCVBNM")
    for i, name in enumerate(order):
        g = glyphs[name]
        scale = min(74 / g.width, 74 / g.height)
        resized = g.resize((max(1, int(g.width * scale)), max(1, int(g.height * scale))), Image.Resampling.LANCZOS)
        x = (i % 14) * 90 + (90 - resized.width) // 2
        y = (i // 14) * 90 + (90 - resized.height) // 2
        sheet.paste(resized, (x, y), resized)
    sheet.save(ROOT / "_参考预览" / "字母核对.png")

    jump = ink(ICONS.crop((430, 5, 790, 270)), 8)
    save_new(jump, KEY_DIR / "Jump.png")
    eyes = ink(ICONS.crop((20, 40, 290, 250)), 8)
    save_new(eyes, KEY_DIR / "Eyes.png")
    dialogue = ink(NEW.crop((450, 150, 1650, 640)), 6)
    save_new(dialogue, DIALOGUE_DIR / "Box.png")
    print("dialogue", dialogue.size)


if __name__ == "__main__":
    main()
