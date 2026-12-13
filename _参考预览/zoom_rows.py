from PIL import Image
im = Image.open(r"E:\ZhangYunhao_Project04\_参考预览\字母带.png")
w, h = im.size
out = r"E:\ZhangYunhao_Project04\_参考预览\字母"
# three rows, two halves
rows = [(0, 230), (190, 430), (360, 580)]
for r, (y0, y1) in enumerate(rows):
    mid = w // 2
    im.crop((0, y0, mid, y1)).save(f"{out}\\row{r}a.png")
    im.crop((mid, y0, w, y1)).save(f"{out}\\row{r}b.png")
    print(r, y0, y1, w)
