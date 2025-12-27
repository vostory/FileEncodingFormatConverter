#!/usr/bin/env python3
import argparse
from PIL import Image
import os

def generate_icon(input_image_path, output_icon_path, sizes=None):
    """生成多种尺寸的ICO格式图标"""
    if sizes is None:
        sizes = [16, 32, 48, 64, 128, 256]
    
    # 确保输出目录存在
    output_dir = os.path.dirname(output_icon_path)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    try:
        # 打开输入图片
        img = Image.open(input_image_path)
        
        # 如果图片不是RGBA模式，转换为RGBA
        if img.mode != 'RGBA':
            img = img.convert('RGBA')
        
        # 生成ICO文件
        img.save(output_icon_path, format='ICO', sizes=[(size, size) for size in sizes])
        
        print(f"成功生成图标: {output_icon_path}")
        print(f"包含尺寸: {', '.join([f'{size}x{size}' for size in sizes])}")
        
        return True
    except Exception as e:
        print(f"生成图标失败: {e}")
        return False

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="生成ICO格式图标")
    parser.add_argument("input", help="输入图片路径")
    parser.add_argument("output", help="输出ICO文件路径")
    parser.add_argument("--sizes", nargs="+", type=int, help="要生成的尺寸列表，例如: --sizes 16 32 48")
    
    args = parser.parse_args()
    
    sizes = args.sizes if args.sizes else [16, 32, 48, 64, 128, 256]
    
    generate_icon(args.input, args.output, sizes)
