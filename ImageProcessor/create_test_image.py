#!/usr/bin/env python3
from PIL import Image, ImageDraw

# 创建一个256x256的测试图片
img = Image.new('RGBA', (256, 256), (255, 255, 255, 255))
draw = ImageDraw.Draw(img)

# 绘制一个简单的图形
draw.rectangle([64, 64, 192, 192], fill=(0, 128, 255, 255))
draw.ellipse([96, 96, 160, 160], fill=(255, 255, 255, 255))
draw.line([64, 64, 192, 192], fill=(255, 0, 0, 255), width=5)
draw.line([192, 64, 64, 192], fill=(255, 0, 0, 255), width=5)

# 保存测试图片
img.save('test_input.png', format='PNG')
print("成功创建测试图片: test_input.png")
