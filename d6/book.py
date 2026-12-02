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
    if not os.path.exists(paths):
        return print("还没有记录，先记一笔")
    with open(paths,newline="",encoding="utf-8") as fs:
        readers=csv.reader(fs)
        next(readers,None)
        if next(readers,None) is None:
            return print("还没有记录，先记一笔")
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
        for k,v in m[i].items():
            print(f"{k}:{v}",end="  ")
        print("")
def count_book(path):
    paths=Path(path)
    if not os.path.exists(paths):
        return print("还没有记录，先记一笔")
    with open(paths,newline="",encoding="utf-8") as fs:
        readers=csv.reader(fs)
        next(readers,None)
        if next(readers,None) is None:
            return print("还没有记录，先记一笔")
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
    ans=None
    tmp=path+".tmp"
    with open(path,newline="",encoding="utf-8") as fin,\
         open(tmp,'w',newline="",encoding='utf-8') as fout:
             reader=csv.DictReader(fin)
             writer=csv.DictWriter(fout,fieldnames=reader.fieldnames)
             writer.writeheader()
             for row in reader:
                 if int(row["id"])==int(target_id):
                     ans=True
                     continue
                 writer.writerow(row)
    if ans is True:
        os.replace(tmp,path)
    else:
        print("找不到ID："+str(target_id))

def main():
    su='5'
    name='out.csv'
    while su!='0':
        su=input("请输入数字进行选择→ 1:记一笔 2:看列表 3:看统计 4:删除 0:退出 ")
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
                if s2<0 or s3<0:
                    print("金额不能为负数")
                    continue
                rex=None
                pathls=Path(name)
                if os.path.exists(pathls):
                    with open(pathls,newline="",encoding="utf-8") as f:
                        reader=csv.DictReader(f)
                        for row in reader:
                            if int(row["id"])==s0:
                                print(f"id:{s0}已存在")
                                rex=True
                if rex is True:continue
            except ValueError:
                print("格式错误，需要五个字段：数字id,数字日期,数字收入,数字支出,备注")
                continue

            write_csv(name,s)
        elif su=='2':
            sorted_top10(name)
        elif su=='3':
            count_book(name)
        elif su=='4':
            target_id=input("请输入需要删除的id:")
            try:
                del_id=int(target_id)
            except ValueError:
                print("输入错误，请输入数字")
                continue
            delete_record(name,del_id)
        elif su=='0':
            break

        else:
            print("没有这个选项"+su)
if __name__=="__main__":
    main()
