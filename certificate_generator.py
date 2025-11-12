#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
奖状生成器 - 根据Excel数据自动生成奖状图片
"""

import pandas as pd
from PIL import Image, ImageDraw, ImageFont
import os
from datetime import datetime

class CertificateGenerator:
    def __init__(self):
        # 获取当前脚本所在目录
        self.base_dir = os.path.dirname(os.path.abspath(__file__))
        
        # 使用相对路径 - 更灵活，不依赖绝对路径
        self.template_path = os.path.join(self.base_dir, "template", "目标样式.jpeg.webp")
        self.excel_path = os.path.join(self.base_dir, "template", "students_awards.xlsx")
        self.output_dir = os.path.join(self.base_dir, "output")
        
        # 创建输出目录
        os.makedirs(self.output_dir, exist_ok=True)
        
        # 字体配置（使用系统内置中文字体）
        self.font_configs = {
            'name': {'size': 28, 'color': (255, 0, 0)},    # 红色，便于观察
            'course': {'size': 24, 'color': (0, 255, 0)},  # 绿色
            'award': {'size': 32, 'color': (0, 0, 255)},   # 蓝色
            'date': {'size': 20, 'color': (255, 0, 0)}   # 橙色
        }
        
        # 文字位置配置（基于775x550的webp模板）
        # 按照用户要求精确设置位置 - 第四次微调（仅调整姓名100像素）
        self.text_positions = {
        'name': (132, 175),       
        'course': (332, 222),     
        'award': (347, 305),      
        'date_year': (470, 415),      
        'date_month': (545, 415),    
        'date_day': (595, 415)  
        }
        
    def load_template(self):
        """加载奖状模板"""
        try:
            return Image.open(self.template_path)
        except Exception as e:
            print(f"❌ 加载模板图片失败: {e}")
            return None
    
    def get_chinese_font(self, size):
        """获取中文字体 - 与position_tester.py保持一致"""
        try:
            return ImageFont.truetype('/System/Library/Fonts/STHeiti Light.ttc', size)
        except:
            try:
                return ImageFont.truetype('/System/Library/Fonts/PingFang.ttc', size)
            except:
                return ImageFont.load_default()
    
    def draw_centered_text(self, draw, text, position, font, color):
        """绘制居中文本"""
        # 获取文本边界框
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # 计算居中对齐位置
        x = position[0] - text_width // 2
        y = position[1] - text_height // 2
        
        draw.text((x, y), text, font=font, fill=color)
    
    def generate_certificate(self, student_info):
        """为单个学生生成奖状"""
        # 加载模板
        template = self.load_template()
        if template is None:
            return None
        
        # 使用原始模板尺寸（775×550），与position_tester.py保持一致
        # 创建绘图对象
        draw = ImageDraw.Draw(template)
        
        # 获取学生信息
        name = student_info.get('姓名', '')
        course = student_info.get('课程名称', '')
        award = student_info.get('奖项', '')
        class_name = student_info.get('班级', '')
        current_date = datetime.now()
        year = current_date.strftime("%Y")
        month = current_date.strftime("%m")
        day = current_date.strftime("%d")
        
        # 绘制各个文本元素 - 使用左对齐，与position_tester.py保持一致
        
        # 1. 学生姓名
        name_font = self.get_chinese_font(self.font_configs['name']['size'])
        draw.text(self.text_positions['name'], name, 
                 font=name_font, fill=self.font_configs['name']['color'])
        
        # 2. 课程名称
        course_font = self.get_chinese_font(self.font_configs['course']['size'])
        course_text = f"{course}"
        # course_text = f"在 {course} 课程中"
        draw.text(self.text_positions['course'], course_text, 
                 font=course_font, fill=self.font_configs['course']['color'])
        
        # 3. 奖项
        award_font = self.get_chinese_font(self.font_configs['award']['size'])
        award_text = f"{award}"
        # award_text = f"荣获 {award}"
        draw.text(self.text_positions['award'], award_text, 
                 font=award_font, fill=self.font_configs['award']['color'])
        
        # 4. 日期（分解为年月日）
        date_font = self.get_chinese_font(self.font_configs['date']['size'])
        draw.text(self.text_positions['date_year'], year, 
                 font=date_font, fill=self.font_configs['date']['color'])
        draw.text(self.text_positions['date_month'], month, 
                 font=date_font, fill=self.font_configs['date']['color'])
        draw.text(self.text_positions['date_day'], day, 
                 font=date_font, fill=self.font_configs['date']['color'])
        
        return template
    
    def save_certificate(self, image, student_name, award_name):
        """保存生成的奖状"""
        filename = f"{student_name}_{award_name}.jpg"
        filepath = os.path.join(self.output_dir, filename)
        
        try:
            image.save(filepath, 'JPEG', quality=95)
            print(f"✅ 已生成: {filename}")
            return filepath
        except Exception as e:
            print(f"❌ 保存失败 {filename}: {e}")
            return None
    
    def generate_all_certificates(self):
        """批量生成所有奖状"""
        print("🎯 开始生成奖状...")
        
        # 读取Excel数据
        try:
            df = pd.read_excel(self.excel_path)
            print(f"📊 共找到 {len(df)} 条学生记录")
        except Exception as e:
            print(f"❌ 读取Excel失败: {e}")
            return
        
        # 生成每个学生的奖状
        success_count = 0
        for index, row in df.iterrows():
            print(f"\n📝 正在处理第 {index + 1} 个学生...")
            
            # 生成奖状图片
            certificate = self.generate_certificate(row)
            if certificate:
                # 保存图片
                filepath = self.save_certificate(
                    certificate, 
                    row['姓名'], 
                    row['奖项']
                )
                if filepath:
                    success_count += 1
        
        print(f"\n🎉 奖状生成完成！成功生成 {success_count}/{len(df)} 张奖状")
        print(f"📁 输出目录: {self.output_dir}")

def main():
    """主函数"""
    generator = CertificateGenerator()
    generator.generate_all_certificates()

if __name__ == "__main__":
    main()