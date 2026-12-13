import subprocess
from pathlib import Path

ffmpeg = r"C:\Program Files\BlueStacks_nxt\ffmpeg.exe"
src = Path(r"C:\Users\s't'q\Downloads\VID_20261121_152052.mp4")
out = Path(r"E:\ZhangYunhao_Project04\_参考预览\头部视频")
out.mkdir(parents=True, exist_ok=True)
probe = subprocess.run([ffmpeg, "-hide_banner", "-i", str(src)], capture_output=True, text=True)
print(probe.stderr[-1500:])
subprocess.run(
    [
        ffmpeg, "-y", "-hide_banner", "-i", str(src),
        "-vf", "fps=1/2,scale=960:-1",
        "-frames:v", "12",
        str(out / "frame_%02d.jpg"),
    ],
    check=True,
)
print("frames", len(list(out.glob("frame_*.jpg"))))
