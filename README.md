# 🏆 学生奖状生成器

一个基于Python的自动化奖状生成工具，能够根据Excel数据批量生成个性化的奖状图片。

## 📋 项目简介

本项目可以根据Excel表格中的学生信息，自动在奖状模板上添加姓名、课程、奖项等信息，批量生成高质量的奖状图片。支持中文字体，操作简单，适合学校、培训机构等场景使用。

## ✨ 功能特点

- 🎯 **批量生成**：一次性处理多个学生的奖状
- 🖼️ **模板化**：使用图片模板，可自定义奖状样式
- 📝 **Excel驱动**：从Excel表格读取学生信息
- 🌈 **多色彩支持**：不同文字元素可使用不同颜色
- 🔤 **中文支持**：内置中文字体支持
- 📱 **跨平台**：支持Windows、macOS、Linux

## 📁 项目结构

```
students_awards/
├── certificate_generator.py    # 主程序文件
├── template/                   # 模板文件夹
│   ├── 目标样式.jpeg.webp     # 奖状模板图片
│   └── students_awards.xlsx   # 学生数据Excel文件
├── output/                     # 生成的奖状输出目录
├── venv/                       # Python虚拟环境
└── README.md                  # 项目说明文档
```

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone <项目地址>
cd students_awards
```

### 2. 创建虚拟环境（推荐）

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate
```

### 3. 安装依赖包

```bash
# 确保虚拟环境已激活
pip install pandas pillow openpyxl
```

### 4. 准备数据

编辑 `template/students_awards.xlsx` 文件，按以下格式添加学生信息：

| 姓名 | 课程名称 | 奖项 | 班级 |
|------|----------|------|------|
| 张三 | 数学 | 优秀奖 | 一班 |
| 李四 | 英语 | 进步奖 | 二班 |

### 5. 运行程序

```bash
python certificate_generator.py
```

程序将自动读取Excel数据，生成对应的奖状图片并保存到 `output/` 目录。

## 📊 Excel数据格式说明

Excel文件需要包含以下列：

- **姓名**：学生姓名
- **课程名称**：课程或活动名称
- **奖项**：获得的奖项名称
- **班级**：学生所在班级（可选）

## 🎨 自定义配置

### 修改文字位置

在 `certificate_generator.py` 中修改 `text_positions` 字典：

```python
self.text_positions = {
    'name': (132, 175),      # 姓名位置 (x, y)
    'course': (332, 222),    # 课程位置
    'award': (347, 305),     # 奖项位置
    'date_year': (470, 415), # 年份位置
    'date_month': (545, 415), # 月份位置
    'date_day': (595, 415)   # 日期位置
}
```

### 修改文字样式

在 `font_configs` 中调整字体大小和颜色：

```python
self.font_configs = {
    'name': {'size': 28, 'color': (255, 0, 0)},    # 红色
    'course': {'size': 24, 'color': (0, 255, 0)},  # 绿色
    'award': {'size': 32, 'color': (0, 0, 255)},   # 蓝色
    'date': {'size': 20, 'color': (255, 0, 0)}     # 橙色
}
```

### 更换模板图片

1. 将你的奖状模板图片放入 `template/` 目录
2. 在代码中修改模板路径：
   ```python
   self.template_path = os.path.join(self.base_dir, "template", "你的模板图片.jpg")
   ```
3. 根据新模板调整文字位置坐标

## 🛠️ 技术栈

- **Python 3.13+**：主要编程语言
- **Pandas**：Excel数据处理
- **Pillow (PIL)**：图片处理
- **OpenPyXL**：Excel文件读取

## 🔧 常见问题

### Q: 运行时报错找不到字体？
A: 程序会自动尝试系统字体，如果找不到合适的字体，会使用默认字体。你可以在 `get_chinese_font()` 方法中添加更多字体路径。

### Q: 生成的图片质量不好？
A: 可以在保存图片时调整质量参数：
```python
image.save(filepath, 'JPEG', quality=95)  # 质量值1-100
```

### Q: Excel文件格式错误？
A: 确保Excel文件是第一行是表头，包含必需的列名（姓名、课程名称、奖项）。

### Q: 文字位置不准确？
A: 使用 `position_tester.py` 工具来测试和调整文字位置。

## 📋 使用建议

1. **备份数据**：修改Excel前建议备份原始数据
2. **小批量测试**：先用少量数据测试，确认效果后再批量生成
3. **模板优化**：使用高分辨率的模板图片，确保生成的奖状清晰
4. **字体选择**：选择支持中文的字体，确保文字显示正常

## 🤝 贡献

欢迎提交Issue和Pull Request来改进这个项目！

## 📄 许可证

本项目采用MIT许可证，详见LICENSE文件。

---

**Happy Awarding! 🎉**