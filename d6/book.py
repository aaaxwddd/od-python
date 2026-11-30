import os
import csv
from pathlib import Path


def write_csv(path,s):
    paths=Path(path)
    with open(paths,"a",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=["id","time","income","expenditure","remarks"])
        if paths.stat().st_size==0:
            writer.writeheader()
        writer.writerow({"id":int(s[0]),"time":s[1],"income":s[2],"expenditure":s[3],"remarks":s[4]})
    print("已写入")


def sorted_top10(path):
    paths=Path(path)
    with open(paths,"r",newline="",encoding="utf-8") as f:
        reader=csv.DictReader(f)
        rows=[]
        for x in reader:
            raw=(x.get("time") or "").strip()
            if not raw:
                continue
            try:
                t=int(raw)
            except ValueError:
                continue
            x["time"]=t
            rows.append(x)
        
        m=sorted(rows,key=lambda x:x["time"],reverse=True)[:10]
    for i in range(0,len(m)):
        print(m[i])
def count_book(path):
    paths=Path(path)
    count_income=0
    count_expenditure=0
    with open(paths,"r",newline="",encoding="utf-8") as f:
        reader=csv.DictReader(f)
        for row in reader:
            try:
                count_income+=int(row["income"])
                count_expenditure+=int(row["expenditure"])
            except(TypeError,ValueError):
                continue

    surplus=count_income-count_expenditure
    print(f"总收入:{count_income}")
    print(f"总支出:{count_expenditure}")
    if surplus>=0:
        print(f"盈余:{surplus}")
    else:
        print(f"亏损:{surplus}")

def delete_record(path,target_id):
    tmp=path+".tmp"
    with open(path,newline="",encoding="utf-8") as fin,\
         open(tmp,'w',newline="",encoding='utf-8') as fout:
             reader=csv.DictReader(fin)
             writer=csv.DictWriter(fout,fieldnames=reader.fieldnames)
             writer.writeheader()
             for row in reader:
                 if int(row["id"])==int(target_id):
                     continue
                 writer.writerow(row)
    os.replace(tmp,path)

def main():
    su='5'
    name='out.csv'
    while su!='0':
        su=input("请输入数字进行选择→ 1:记一笔 2:看列表 3:看统计 4:删除 0:退出")
        if su=='1':
            text=input("请输入一行文本:id,日期(20261130),收入,支出,备注")
            s=text.strip().replace(","," ").split()
            #s=[x.strip() for x in text.split(",")]
            if len(s) !=5:
                print("格式错误，需要五个字段：数字id,数字日期,数字收入,数字支出,备注")
                continue
            try:
                s0=int(s[0])
                s1=int(s[1])
                s2=int(s[2])
                s3=int(s[3])
            except ValueError:
                print("格式错误，需要五个字段：数字id,数字日期,数字收入,数字支出,备注")
                continue
            write_csv(name,s)
        if su=='2':
            sorted_top10(name)
        if su=='3':
            count_book(name)
        if su=='4':
            target_id=int(input("请输入需要删除的id"))
            delete_record(name,target_id)
        if su=='0':
            break

if __name__=="__main__":
    main()
