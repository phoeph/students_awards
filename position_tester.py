#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
奖状文字位置测试器 - 可视化调整工具
可以实时预览文字位置并生成调整建议
"""

from PIL import Image, ImageDraw, ImageFont
import os
from datetime import datetime

def test_positions():
    """测试并显示当前文字位置"""
    # 打开webp模板
    template_path = "/Users/Leo/unicom/project/trae-project/template/目标样式.jpeg.webp"
    template = Image.open(template_path)
    
    # 创建测试版本
    test_img = template.copy()
    draw = ImageDraw.Draw(test_img)
    
    # 测试数据
    test_data = {
        "name": "林雨轩",
        "course": "Python编程基础", 
        "award": "博学奖",
        "year": "2024",
        "month": "12", 
        "day": "20"
    }
    
    # 当前位置配置（可调整）- 第四次微调（仅调整姓名100像素）
    positions = {
        'name': (132, 175),       
        'course': (332, 222),     
        'award': (347, 305),      
        'year': (470, 415),      
        'month': (545, 415),    
        'day': (595, 415)       
    }
    
    # 字体配置
    font_configs = {
        'name': {'size': 28, 'color': (255, 0, 0)},    # 红色，便于观察
        'course': {'size': 24, 'color': (0, 255, 0)},  # 绿色
        'award': {'size': 32, 'color': (0, 0, 255)},   # 蓝色
        'date': {'size': 20, 'color': (255, 0, 0)}   # 橙色
    }
    
    # 获取字体
    def get_font(size):
        try:
            return ImageFont.truetype('/System/Library/Fonts/STHeiti Light.ttc', size)
        except:
            try:
                return ImageFont.truetype('/System/Library/Fonts/PingFang.ttc', size)
            except:
                return ImageFont.load_default()
    
    # 绘制测试文字
    draw.text(positions['name'], test_data['name'], 
              font=get_font(font_configs['name']['size']), 
              fill=font_configs['name']['color'])
    
    draw.text(positions['course'], test_data['course'], 
              font=get_font(font_configs['course']['size']), 
              fill=font_configs['course']['color'])
    
    draw.text(positions['award'], test_data['award'], 
              font=get_font(font_configs['award']['size']), 
              fill=font_configs['award']['color'])
    
    # 绘制日期
    draw.text(positions['year'], test_data['year'], 
              font=get_font(font_configs['date']['size']), 
              fill=font_configs['date']['color'])
    
    draw.text(positions['month'], test_data['month'], 
              font=get_font(font_configs['date']['size']), 
              fill=font_configs['date']['color'])
    
    draw.text(positions['day'], test_data['day'], 
              font=get_font(font_configs['date']['size']), 
              fill=font_configs['date']['color'])
    
    # 添加位置信息文字说明
    info_font = get_font(16)
    info_text = [
        "🔍 当前文字位置测试",
        "红色：姓名位置",
        "绿色：课程位置", 
        "蓝色：奖项位置",
        "橙色：日期位置",
        "",
        "📏 调整建议：",
        "如果文字偏左：增加X坐标",
        "如果文字偏右：减少X坐标",
        "如果文字偏上：增加Y坐标", 
        "如果文字偏下：减少Y坐标",
        "",
        "📐 当前坐标：",
        f"姓名: {positions['name']}",
        f"课程: {positions['course']}",
        f"奖项: {positions['award']}",
        f"年: {positions['year']}",
        f"月: {positions['month']}",
        f"日: {positions['day']}"
    ]
    
    # 在图片右侧添加说明
    y_offset = 50
    for line in info_text:
        draw.text((600, y_offset), line, font=info_font, fill=(255, 255, 255))
        y_offset += 20
    
    # 保存测试图
    output_path = "/Users/Leo/unicom/project/trae-project/position_test.jpg"
    test_img.save(output_path, 'JPEG', quality=95)
    print(f"✅ 位置测试图已生成: {output_path}")
    print("\n📋 使用说明：")
    print("1. 查看生成的测试图，观察彩色文字位置")
    print("2. 告诉我哪个文字需要调整，以及调整方向")
    print("3. 例如：'姓名太靠左，需要向右移动20像素'")
    print("4. 或：'奖项位置太靠下，需要向上移动15像素'")
    
    return positions

if __name__ == "__main__":
    test_positions()