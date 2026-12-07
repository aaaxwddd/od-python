import csv
import os
import sqlite3

BASE_DIR=os.path.dirname(os.path.abspath(__file__))
DB_PATH=os.path.join(BASE_DIR,"books.db")
CSV_PATH=os.path.join(BASE_DIR,"sql_result.csv")

RECORDS=[
    ("支出", 860,  "房租",  "2026-12-01"),
    ("支出", 35,   "午饭",  "2026-12-06"),
    ("支出", 12,   "早饭",  "2026-12-06"),
    ("支出", 240,  "买书",  "2026-12-07"),
    ("支出", 88,   "打车",  "2026-12-07"),
    ("支出", 150,  "聚餐",  "2026-12-07"),
    ("支出", 65,   "水果",  "2026-12-08"),
    ("支出", 20,   "地铁",  "2026-12-08"),
    ("收入", 8000, "工资",  "2026-12-05"),
    ("收入", 200,  "红包",  "2026-12-08"),
]

def main():
    conn=sqlite3.connect(DB_PATH)
    cur=conn.cursor()

    try:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS books(
                id     INTEGER PRIMARY KEY,
                type   TEXT,
                amount INIEGER,
                note   TEXT,
                DAY    TEXT
            )
        """)

        cur.execute("DELETE FROM books")

        for row in RECORDS:
            cur.execute(
                "INSERT INTO books(type,amount,note,day) VALUES(?,?,?,?)",
                row,
            )

        conn.commit()
        print(f"已插入{len(RECORDS)}行->{DB_PATH}")


        print("\n"+"="*56)
        print("Q1 按类型汇总：类型/笔数/合计")
        print("="*56)
        cur.execute("""
            SELECT type,COUNT(*),SUM(amount)
            FROM books
            GROUP BY type
            ORDER BY type
        """)
        q1_rows=cur.fetchall()
        for t,n,s in q1_rows:
            print(f"   {t}   {n}笔    {s} ")

        with open(CSV_PATH,"w",newline="",encoding="utf-8-sig") as f:
            w=csv.writer(f)
            w.writerow(["类型","笔数","合计"])
            w.writerows(q1_rows)
        print(f"  ->已写入{CSV_PATH}")


        print("\n"+"="*56)
        print("Q2 金额>100的记录，按日期倒序（最多五条）")
        print("="*56)
        cur.execute("""
            SELECT *
            FROM books
            WHERE amount>100
            ORDER BY day DESC
            LIMIT 5
        """)
        for r in cur.fetchall():
            print(" ",r)



        print("\n"+"="*56)
        print("Q3 每天的支出合计,按日期升序")
        print("="*56)
        cur.execute("""
            SELECT day,SUM(amount)
            FROM books
            WHERE type='支出'
            GROUP BY day
            ORDER BY day ASC    
        """)
        daily=cur.fetchall()
        top_day,top_sum=max(daily,key=lambda x:x[1])
        for d,s in daily:
            mark="    <--花的最多" if d==top_day else ""
            print(f"    {d}    {s:>5}{mark}")

    finally:
        conn.close()

if __name__=="__main__":
    main()