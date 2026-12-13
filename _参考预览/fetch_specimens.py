import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

out = Path(r"E:\ZhangYunhao_Project04\_参考预览\标本")
out.mkdir(exist_ok=True)
queries = {
    "胳膊": "anatomical arm model museum",
    "心脏": "human heart anatomical model",
    "腿": "anatomical leg model",
    "透镜": "optometry trial lens set",
}
headers = {"User-Agent": "ZhangYunhaoProject/1.0 (local game reference)"}
for name, query in queries.items():
    url = (
        "https://commons.wikimedia.org/w/api.php?action=query&format=json"
        "&generator=search&gsrnamespace=6&gsrlimit=3&prop=imageinfo&iiprop=url|mime"
        "&gsrsearch=" + urllib.parse.quote(query)
    )
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception as exc:
        print("search fail", name, exc)
        break
    pages = list(data.get("query", {}).get("pages", {}).values())
    pages.sort(key=lambda page: page.get("index", 99))
    saved = False
    for page in pages:
        info = page.get("imageinfo", [{}])[0]
        mime = info.get("mime", "")
        if not mime.startswith("image/") or "svg" in mime:
            continue
        src = info["url"]
        ext = ".jpg" if "jpeg" in mime else ".png"
        dest = out / f"{name}{ext}"
        try:
            img = urllib.request.Request(src, headers=headers)
            with urllib.request.urlopen(img, timeout=40) as resp:
                dest.write_bytes(resp.read())
        except Exception as exc:
            print("fail", name, exc)
            continue
        print(name, page.get("title"), dest.name)
        saved = True
        break
    if not saved:
        print("none", name)
    time.sleep(1.2)
