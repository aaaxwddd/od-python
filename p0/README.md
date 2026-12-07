# 文件分类整理工具

一个用python写的命令行小工具：扫描指定文件夹，按文件后缀自动分类（图片/文档/表格/代码/压缩包/其他），移动到对应子目录.支持**dry_run 预览**，先看整理计划再动手。

## 功能特性

- 按后缀自动分类,归类到'图片/'、'文档/' 、'表格/' 、'压缩包/'、'其他/' 
- '--dry-run' 试运行：只打印整理计划，不移动任何文件
- 重名自动改名：目标已有'a.txt'文件时，新文件改名为'a_1.txt'，不覆盖
- 递归扫描子目录；已在分类目录里的文件自动跳过
- 操作日志写入'organizer.log'
- 带pytest测试，覆盖dry-run、重名、无拓展三个场景

## 环境要求
- python 3+
- 标准库('argparse'/'shutil'/'pathlib'/'logging'),无第三方运行时依赖
- 测试需要'pytest'

## 安装

```bash
git clone <https://github.com/aaaxwddd>
cd od-python

#创建并激活虚拟环境(windows PowerShell)
python -m venv .venv
.\.venv\Scripts\Active.psl

python -m pip install pytest
```

## 使用

```bash
#提前预览，不移动文件
python organizer.py --src <你的文件夹路径> --dry-run

#确认预览没问题后，真正执行
python organizer.py --src <你的文件夹路径>
```

### 参数

| 参数 | 必填 | 说明 |
| --- | --- | --- |
|`--src`| 是 | 要整理的源文件夹路径 |
|`--dry-run`| 否 | 试运行，只打印不移动 |
|`-h`/`--help`| 否 | 查看帮助 |


## 输出示例
```text
[试运行]photo.jdp->图片
[试运行]report.pdf->文档
[试运行]data.csv->表格
移动3个，跳过0个
```

## 分类规则
|分类|后缀|
|---|---|
| 图片 | `.jpg` `.jpeg` `.png` `.gif` `.bmp` |
| 文档 | `.pdf` `.docx` `.doc` `.txt` `.md` |
| 表格 | `.csv` `.xlsx` `.xls` |
| 代码 | `.py` `.js` `.html` `.css` `.java` `.sql` |
| 压缩包 | `.zip` `.rar` `.7z` `.tar` `.gz` |
| 其他 | 无扩展名，或不在以上列表中的后缀 |

规则定义在`organizer.py`的`RULES`字典里，相加新类型可以直接改这里。


## 行为说明
- **递归扫描**：`--src` 下所有子目录都会被扫描。
- **跳过已分类文件**：如果文件的父目录名已经是 `图片` / `文档` / … / `其他`，则不再处理，避免反复搬家。
- **重名处理**：目标目录已有同名文件时，依次尝试 `a_1.txt`、`a_2.txt`…，直到找到不冲突的名字。
- **日志**：每次运行会追加写入当前目录的 `organizer.log`，包含每个文件的移动结果和异常信息。


## 测试
```bash
python -m pytest -q
```

期望输出：
```text
...
3 passed in 0.0Xs
```

三个用例分别覆盖：
1. `--dry-run` 不移动、不创建分类目录
2. 目标目录已有同名文件时，新文件重命名为 `a_1`
3. 无扩展名文件归入 `其他`

## 目录结构
```text
.
├── organizer.py          # 主程序
├── p0/
│   └── test_organizer.py # pytest 测试
├── README.md
└── organizer.log         # 运行后生成（已在 .gitignore 中）
```

## 已知限制/下一步

- 不处理隐藏文件（以 `.` 开头）的特殊规则，按普通后缀处理。
- 不处理符号链接的跟随/跳过策略，遇到时按普通文件处理。
- 只在 Windows + Python 3+ 上测试过；Linux/macOS 理论上可用，未验证。
