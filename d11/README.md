# 记账本（Book）

一个命令行记账小工具，用 Python 标准库 `csv` 把记录存到本地 `out.csv`，支持记一笔、看最近 10 条、看收支统计、按 id 删除。

## 功能

- 记一笔：输入 `id 日期 收入 支出 备注`，追加到 CSV
- 看列表：按日期倒序显示最近 10 条
- 看统计：汇总总收入、总支出、盈余/亏损
- 删除：按 id 删除一条记录
- 自动查重：id 已存在时拒绝写入
- 脏数据过滤：列数不对、字段非数字、金额为负、日期不是 8 位的行会被跳过

## 文件结构

```text
d10/
├── books.py     # class Book：load / add / top10 / summary / delete / __str__
├── main.py      # 命令行菜单，负责所有 input/print (菜单 + 打印，只调用 Book 的方法)
├── out.csv      # 数据文件，首次记一笔时自动创建
├── README.md
└── .venv/       #不进git
