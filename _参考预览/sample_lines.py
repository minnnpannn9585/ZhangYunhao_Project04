from PIL import Image

paths = {
    "look": r"E:\ZhangYunhao_Project04\_参考预览\关卡4纸\look_1.png",
    "getit": r"E:\ZhangYunhao_Project04\_参考预览\关卡4纸\getit_0.png",
    "easy": r"E:\ZhangYunhao_Project04\_参考预览\关卡4纸\easy_haha_1.png",
    "haha": r"E:\ZhangYunhao_Project04\_参考预览\关卡4纸\easy_haha_2.png",
    "act": r"E:\ZhangYunhao_Project04\_参考预览\关卡4纸\actually_go_0.png",
    "go": r"E:\ZhangYunhao_Project04\_参考预览\关卡4纸\actually_go_1.png",
}
for name, path in paths.items():
    im = Image.open(path).convert("RGB")
    px = im.load()
    w, h = im.size
    print("\n", name, w, h)
    # sample a mid pixel column of colors every 8 rows
    x = w // 3
    for y in range(0, h, max(1, h // 24)):
        r, g, b = px[x, y]
        print(f"  y{y:4} {r:3} {g:3} {b:3}")
