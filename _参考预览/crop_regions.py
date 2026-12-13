from PIL import Image
im = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\1795333801657.png")
out = r"E:\ZhangYunhao_Project04\_参考预览\新图切片"
im.crop((450, 150, 1650, 640)).save(out + r"\dialogue.png")
im.crop((750, 700, 1550, 980)).save(out + r"\icons.png")
print("ok", im.size)
