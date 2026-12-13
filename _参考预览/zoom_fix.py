from PIL import Image
band = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\字母带.png")
band.crop((840, 190, 1160, 440)).save(r"E:\ZhangYunhao_Project04\_参考预览\字母\zoom_h.png")
band.crop((860, 390, 1200, 575)).save(r"E:\ZhangYunhao_Project04\_参考预览\字母\zoom_m.png")
print("ok")
