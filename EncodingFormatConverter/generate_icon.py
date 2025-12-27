# generate_icon.py
from PIL import Image, ImageDraw
import os

def create_icon():
    # 创建一个 256x256 的 RGBA 图像
    size = 256
    img = Image.new("RGBA", (size, size), (45, 137, 239, 255))  # 蓝色背景
    draw = ImageDraw.Draw(img)

    # 绘制一个简单的白色 "E"（代表 Encoding）
    margin = size // 6
    draw.rectangle(
        [margin, margin, size - margin, size - margin],
        outline="white",
        width=size // 20
    )
    # 写字母 E
    from PIL import ImageFont
    try:
        font = ImageFont.truetype("arial.ttf", size // 2)
    except:
        font = ImageFont.load_default()
    draw.text((size // 2, size // 2), "E", fill="white", font=font, anchor="mm")

    # 保存为 .ico（支持多尺寸）
    icon_sizes = [(16,16), (32,32), (48,48), (64,64), (128,128), (256,256)]
    img.save("app_icon.ico", sizes=icon_sizes)
    print("[+] 图标 app_icon.ico 已生成")

if __name__ == "__main__":
    # 检查是否安装了 Pillow
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("[-] 正在安装 Pillow...")
        import subprocess
        subprocess.check_call(["pip", "install", "Pillow"])
        from PIL import Image, ImageDraw

    create_icon()