from pathlib import Path
text = Path(r"E:\ZhangYunhao_Project04\Assets\Game\Scenes\Level4.unity").read_text(encoding="utf-8")
docs = text.split("--- ")
gos = {}
for doc in docs:
    lines = doc.splitlines()
    if not lines or not lines[0].startswith("!u!1 &"):
        continue
    fid = lines[0].split("&", 1)[1].strip()
    name = active = None
    for line in lines:
        if line.startswith("  m_Name:"):
            name = line.split(":", 1)[1].strip()
        elif line.startswith("  m_IsActive:"):
            active = line.split(":", 1)[1].strip()
    gos[fid] = {"name": name, "active": active}

for doc in docs:
    lines = doc.splitlines()
    if not lines or not lines[0].startswith("!u!4 &"):
        continue
    go = pos = scale = father = None
    for line in lines:
        if line.startswith("  m_GameObject:"):
            go = line.split("{fileID:", 1)[1].split("}")[0].strip()
        elif line.startswith("  m_LocalPosition:"):
            pos = line.split(":", 1)[1].strip()
        elif line.startswith("  m_LocalScale:"):
            scale = line.split(":", 1)[1].strip()
        elif line.startswith("  m_Father:"):
            father = line.split(":", 1)[1].strip()
    info = gos.get(go, {})
    name = info.get("name")
    if name in (None, ""):
        continue
    if name in ("Directional Light", "Main Camera", "EventSystem", "Canvas", "Player", "PlayerCameraRoot", "Systems", "Controls"):
        print(f"{name:16} active={info.get('active')} pos={pos} scale={scale}")
        continue
    print(f"{name:16} active={info.get('active')} pos={pos} scale={scale} father={father}")
