import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

out = Path(r"E:\ZhangYunhao_Project04\_参考预览\标本")
out.mkdir(exist_ok=True)
queries = {
    "胳膊": "anatomical arm model",
    "心脏": "anatomical human heart model",
    "腿": "anatomical leg bones model",
    "透镜": "optometry trial lens",
}
headers = {"User-Agent": "ZhangYunhaoProject/1.0 (local game reference)"}
for name, query in queries.items():
    url = (
        "https://commons.wikimedia.org/w/api.php?action=query&format=json"
        "&generator=search&gsrnamespace=6&gsrlimit=1&prop=pageimages&piprop=thumbnail|name"
        "&pithumbsize=640&gsrsearch=" + urllib.parse.quote(query)
    )
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception as exc:
        print("search fail", name, type(exc).__name__, exc)
        break
    pages = list(data.get("query", {}).get("pages", {}).values())
    if not pages:
        print("empty", name)
        continue
    page = pages[0]
    thumb = page.get("thumbnail", {}).get("source")
    title = page.get("title")
    print("hit", name, title, thumb)
    if not thumb:
        continue
    ext = ".png" if ".png" in thumb.lower() else ".jpg"
    dest = out / f"{name}{ext}"
    try:
        img = urllib.request.Request(thumb, headers=headers)
        with urllib.request.urlopen(img, timeout=25) as resp:
            dest.write_bytes(resp.read())
        print("saved", dest.name, dest.stat().st_size)
    except Exception as exc:
        print("thumb fail", name, type(exc).__name__, exc)
        break
    time.sleep(1.5)
