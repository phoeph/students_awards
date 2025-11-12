#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
检查Excel文件结构的脚本
"""

import sys
try:
    import pandas as pd
    print("✓ pandas 已安装")
except ImportError:
    print("✗ pandas 未安装，请先安装: pip3 install pandas openpyxl")
    sys.exit(1)

try:
    from PIL import Image, ImageDraw, ImageFont
    print("✓ Pillow 已安装")
except ImportError:
    print("✗ Pillow 未安装，请先安装: pip3 install Pillow")
    sys.exit(1)

def check_excel_structure():
    """检查Excel文件结构"""
    try:
        # 读取Excel文件
        df = pd.read_excel('/Users/Leo/unicom/project/trae-project/template/students_awards.xlsx')
        
        print(f"\n📊 Excel文件信息:")
        print(f"行数: {len(df)}")
        print(f"列数: {len(df.columns)}")
        print(f"列名: {list(df.columns)}")
        
        print(f"\n📋 前3行数据:")
        print(df.head(3))
        
        return df
        
    except Exception as e:
        print(f"读取Excel文件失败: {e}")
        return None

def check_image():
    """检查背景图片"""
    try:
        img = Image.open('/Users/Leo/unicom/project/trae-project/template/certificate_bg.jpg')
        print(f"\n🖼️ 背景图片信息:")
        print(f"尺寸: {img.size}")
        print(f"格式: {img.format}")
        return img
    except Exception as e:
        print(f"读取背景图片失败: {e}")
        return None

if __name__ == "__main__":
    print("🔍 检查文件结构...")
    df = check_excel_structure()
    img = check_image()
    
    if df is not None and img is not None:
        print("\n✅ 文件检查完成！")
    else:
        print("\n❌ 文件检查失败！")