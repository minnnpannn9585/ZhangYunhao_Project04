import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

out = Path(r"E:\ZhangYunhao_Project04\_参考预览\乐高")
out.mkdir(exist_ok=True)
queries = {
    "凸点": "Lego brick studs top",
    "底面": "Lego brick underside tubes",
    "方块": "Lego 4x4 brick",
}
headers = {"User-Agent": "ZhangYunhaoProject/1.0 (local game reference)"}
for name, query in queries.items():
    url = (
        "https://commons.wikimedia.org/w/api.php?action=query&format=json"
        "&generator=search&gsrnamespace=6&gsrlimit=4&prop=pageimages&piprop=thumbnail|name"
        "&pithumbsize=800&gsrsearch=" + urllib.parse.quote(query)
    )
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    pages = list(data.get("query", {}).get("pages", {}).values())
    pages.sort(key=lambda page: page.get("index", 99))
    saved = False
    for page in pages:
        title = page.get("title", "")
        thumb = page.get("thumbnail", {}).get("source")
        low = title.lower()
        print("hit", name, title)
        if not thumb or any(word in low for word in (".pdf", "svg", "logo", "minifig", "person")):
            continue
        ext = ".png" if ".png" in thumb.lower() else ".jpg"
        dest = out / f"{name}{ext}"
        img = urllib.request.Request(thumb, headers=headers)
        with urllib.request.urlopen(img, timeout=25) as resp:
            dest.write_bytes(resp.read())
        print("saved", dest.name, dest.stat().st_size, title)
        saved = True
        break
    if not saved:
        print("none", name)
    time.sleep(1.2)
