from pathlib import Path

root = Path(r"E:\ZhangYunhao_Project04\Assets\Game\Scenes")
old_body = """  m_Height: 3
  m_Radius: 0.36
  m_SlopeLimit: 45
  m_StepOffset: 0.25
  m_SkinWidth: 0.02
  m_MinMoveDistance: 0
  m_Center: {x: 0, y: 1.5, z: 0}"""
new_body = """  m_Height: 2.2
  m_Radius: 0.36
  m_SlopeLimit: 45
  m_StepOffset: 0.25
  m_SkinWidth: 0.02
  m_MinMoveDistance: 0
  m_Center: {x: 0, y: 1.1, z: 0}"""
scale = """    - target: {fileID: 919132149155446097, guid: cd57e5b5f07215f45aa5bb4093b1364b, type: 3}
      propertyPath: m_Name
      value: FishbowlAstronaut
      objectReference: {fileID: 0}
    - target: {fileID: -8679921383154817045, guid: cd57e5b5f07215f45aa5bb4093b1364b, type: 3}
      propertyPath: m_LocalScale.x
      value: 0.733333
      objectReference: {fileID: 0}
    - target: {fileID: -8679921383154817045, guid: cd57e5b5f07215f45aa5bb4093b1364b, type: 3}
      propertyPath: m_LocalScale.y
      value: 0.733333
      objectReference: {fileID: 0}
    - target: {fileID: -8679921383154817045, guid: cd57e5b5f07215f45aa5bb4093b1364b, type: 3}
      propertyPath: m_LocalScale.z
      value: 0.733333
      objectReference: {fileID: 0}"""
name_only = """    - target: {fileID: 919132149155446097, guid: cd57e5b5f07215f45aa5bb4093b1364b, type: 3}
      propertyPath: m_Name
      value: FishbowlAstronaut
      objectReference: {fileID: 0}"""

for path in sorted(root.glob("Level*.unity")):
    text = path.read_text(encoding="utf-8")
    bodies = text.count(old_body)
    names = text.count(name_only)
    if "m_LocalScale.x\n      value: 0.733333" in text:
        print(path.name, "already scaled")
        continue
    if bodies != 1 or names != 1:
        raise SystemExit(f"{path.name} bodies {bodies} names {names}")
    text = text.replace(old_body, new_body, 1).replace(name_only, scale, 1)
    path.write_text(text, encoding="utf-8")
    print(path.name, "ok")
