from pathlib import Path
from PIL import Image

ids = [
    "1795408148578",
    "1795408105990",
    "1795407980671",
    "1795406493956",
    "1795406414760",
    "1795406305128",
    "1795406060871",
]
src_dir = Path(r"C:\Users\s't'q\Downloads")
out = Path(r"E:\ZhangYunhao_Project04\_参考预览\手写句子")
out.mkdir(parents=True, exist_ok=True)
for name in ids:
    im = Image.open(src_dir / (name + ".psd")).convert("RGB")
    dest = out / (name + ".png")
    im.save(dest, optimize=True)
    print(name, im.size)
