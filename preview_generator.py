#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
奖状预览生成器 - 展示第一个奖状的效果
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_preview():
    """创建第一个奖状的预览"""
    # 读取第一个生成的奖状
    output_dir = "/Users/Leo/unicom/project/trae-project/output"
    files = sorted(os.listdir(output_dir))
    
    if not files:
        print("❌ 没有找到生成的奖状文件")
        return
    
    first_certificate = os.path.join(output_dir, files[0])
    
    try:
        # 打开奖状图片
        img = Image.open(first_certificate)
        
        # 创建预览版本（缩小尺寸以便查看）
        preview_size = (533, 400)  # 原尺寸的一半
        preview = img.resize(preview_size, Image.Resampling.LANCZOS)
        
        # 保存预览图
        preview_path = "/Users/Leo/unicom/project/trae-project/certificate_preview.jpg"
        preview.save(preview_path, 'JPEG', quality=90)
        
        print(f"✅ 预览图已生成: {preview_path}")
        print(f"📋 预览的是: {files[0]}")
        
        # 显示图片信息
        print(f"\n📊 奖状信息:")
        print(f"尺寸: {img.size}")
        print(f"文件大小: {os.path.getsize(first_certificate) / 1024:.1f} KB")
        
        return preview_path
        
    except Exception as e:
        print(f"❌ 生成预览失败: {e}")
        return None

if __name__ == "__main__":
    create_preview()