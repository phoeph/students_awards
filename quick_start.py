#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
奖状生成器 - 快速示例
这个脚本展示了如何使用奖状生成器的基本功能
"""

import os
import sys

# 确保我们在正确的目录下
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

def check_requirements():
    """检查必要的文件是否存在"""
    print("🔍 检查项目文件...")
    
    required_files = {
        "template/目标样式.jpeg.webp": "奖状模板图片",
        "template/students_awards.xlsx": "学生数据Excel文件",
        "certificate_generator.py": "主程序文件"
    }
    
    missing_files = []
    for file_path, description in required_files.items():
        if not os.path.exists(file_path):
            missing_files.append(f"  ❌ {file_path} - {description}")
        else:
            print(f"  ✅ {file_path}")
    
    if missing_files:
        print("\n⚠️  发现缺失的文件:")
        for missing in missing_files:
            print(missing)
        return False
    
    print("✅ 所有必要文件都存在！\n")
    return True

def check_virtual_env():
    """检查虚拟环境"""
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("✅ 虚拟环境已激活")
        return True
    else:
        print("⚠️  未检测到虚拟环境，建议先激活虚拟环境:")
        print("   source venv/bin/activate  # macOS/Linux")
        print("   venv\\Scripts\\activate     # Windows")
        return False

def check_dependencies():
    """检查依赖包"""
    print("📦 检查依赖包...")
    required_packages = ['pandas', 'PIL', 'openpyxl']
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'PIL':
                from PIL import Image
            else:
                __import__(package)
            print(f"  ✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"  ❌ {package}")
    
    if missing_packages:
        print(f"\n⚠️  缺失的依赖包: {', '.join(missing_packages)}")
        print("请运行: pip install pandas pillow openpyxl")
        return False
    
    print("✅ 所有依赖包都已安装！\n")
    return True

def main():
    """主函数 - 运行检查和使用示例"""
    print("🎯 奖状生成器 - 快速检查工具")
    print("=" * 40)
    
    # 检查项目完整性
    if not check_requirements():
        print("\n❌ 项目文件不完整，请确保所有文件都存在")
        return
    
    # 检查虚拟环境
    check_virtual_env()
    print()
    
    # 检查依赖包
    if not check_dependencies():
        print("\n❌ 依赖包未完全安装")
        return
    
    print("🎉 项目检查完成！一切就绪！")
    print("\n📋 使用步骤:")
    print("1. 编辑 template/students_awards.xlsx 添加学生数据")
    print("2. 运行: python certificate_generator.py")
    print("3. 生成的奖状将在 output/ 目录中")
    
    # 直接运行奖状生成器
    print("\n🏃 正在启动奖状生成器...\n")
    try:
        from certificate_generator import CertificateGenerator
        generator = CertificateGenerator()
        generator.generate_all_certificates()
    except Exception as e:
        print(f"❌ 运行出错: {e}")
        print("请手动运行: python certificate_generator.py")

if __name__ == "__main__":
    main()