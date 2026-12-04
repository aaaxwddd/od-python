import os
import csv
import re
from pathlib import Path

class Book:
    def __init__(self,path):
        self.rows=[]
        self.path=Path(path)

    def load(self):
        self.rows=[]
        if not self.path.exists() or self.path.stat().st_size==0:
            return
        with open(self.path,newline="",encoding="utf-8") as f:
            reader=csv.DictReader(f,restkey="__extra__",restval=None)
            if reader.fieldnames is None:
                return
            if len(reader.fieldnames) !=5:
                print("表头列数不对")
                return
            for row in reader:
                try:
                    if "__extra__" in row:       continue
                    if None in row.values():  continue
                    if int(row['income'])<0 or int(row['expenditure'])<0 or int(row['id'])<0 or len(row['time'])!=8:continue
                except (TypeError,ValueError):
                    continue
                self.rows.append({
                    "id":row['id'],
                    "time":row['time'],
                    "income":row['income'],
                    "expenditure":row['expenditure'],
                    "remarks":row['remarks']
                })
    @staticmethod
    def parse(text):
        #parts=text.strip().replace(","," ").split()
        #parts=[x.strip() fpr x in text.split(",")
        parts=re.split(r"[,\s]+",text.strip(),maxsplit=4)
        
        if len(parts)!=5:
            raise ValueError("需要五个字段")
        parts[4]=parts[4].strip()
        if len(parts[1])!=8:
            raise ValueError("日期格式不对，需要类似于20261030")
        try:
            rid=int(parts[0])
            t=int(parts[1])
            income=int(parts[2])
            expenditure=int(parts[3])
        except ValueError:
            raise ValueError("id/日期/收入/支出 必须是整数")
        if income<0 or expenditure<0:
            raise ValueError("收入/支出 不能小于0")
        if rid<0:
            raise ValueError("id 不能为负数")
        return rid,t,income,expenditure,parts[4]
        
  
    def add(self,id,date,inc,exp,note):
        rex=None
        if os.path.exists(self.path) and self.path.stat().st_size!=0:
            with open(self.path,newline="",encoding="utf-8") as fs:
                reader=csv.DictReader(fs)
                for row in reader:
                    try:
                        if int(row["id"])==id: 
                            rex=True
                            break
                    except (TypeError,ValueError): continue
        if rex is True: return print("id已存在")
        with open(self.path,'a',newline="",encoding="utf-8") as f:
            writer=csv.DictWriter(f,fieldnames=["id","time","income","expenditure","remarks"])
            if self.path.stat().st_size==0:
                writer.writeheader()
            writer.writerow({"id":id,"time":date,"income":inc,"expenditure":exp,"remarks":note})
        print("已写入")

    def top10(self):
        if not os.path.exists(self.path):
            print("还没有记录，先记一笔")
            return []
        with open(self.path,newline="",encoding="utf-8") as fs:
            readers=csv.reader(fs)
            next(readers,None)
            if next(readers,None) is None:
                print("还没有记录，先记一笔")
                return []
        with open(self.path,"r",newline="",encoding="utf-8") as f:
            reader=csv.DictReader(f)
            row_s=[]
            for x in reader:
                raw=(x.get("time") or "").strip()
                if not raw:
                    continue
                try:
                    t=int(raw)
                except ValueError:
                    continue
                x["time"]=t
                row_s.append(x)
            m=sorted(row_s,key=lambda x:x["time"],reverse=True)[:10]
        """for i in range(0,len(m)):
            for k,v in m[i].items():
                print(f"{k}:{v}",end="  ")
            print("")
        """          
        return m   
                  
    def summary(self):
        if not os.path.exists(self.path): return print("还没有记录，先记一笔")
        with open(self.path,newline="",encoding="utf-8") as fs:
            readers=csv.reader(fs)
            next(readers,None)
            if next(readers,None) is None:
                print("还没有记录，先记一笔")
                return None
        count_income=0
        count_expenditure=0
        with open(self.path,"r",newline="",encoding="utf-8") as f:
            reader=csv.DictReader(f)
            for row in reader:
                try:
                    count_income+=int(row["income"])
                except (TypeError,ValueError):
                    pass
                try:
                    count_expenditure+=int(row["expenditure"])
                except (TypeError,ValueError):
                    pass
        surplus=count_income-count_expenditure
        print(f"总收入:{count_income}")
        print(f"总支出:{count_expenditure}")
        if surplus>=0:
            print(f"盈余:{surplus}")
        else:
            print(f"亏损:{surplus}")

    def delete(self,id):
        ans=None
        if not os.path.exists(self.path): 
            print("文件不存在")
            return None
        if self.path.stat().st_size==0:
            print("文件为空,没有可删除的记录")
            return None
        tmp=str(self.path)+".tmp"
        with open(self.path,newline="",encoding="utf-8") as fin,\
            open(tmp,'w',newline="",encoding='utf-8') as fout:
                reader=csv.DictReader(fin)
                writer=csv.DictWriter(fout,fieldnames=reader.fieldnames)
                writer.writeheader()
                for row in reader:
                    try:
                        if int(row["id"])==int(id):
                            ans=True
                            continue
                        writer.writerow(row)
                    except (TypeError,ValueError):
                        writer.writerow(row)
        if ans is True:
            os.replace(tmp,self.path)
        else:
            if os.path.exists(tmp):
                os.remove(tmp)
            print("找不到id："+str(id))
        return ans
            
    def __str__(self):
        return f"记录的文件路径为{self.path}"

def main():
    book=Book("out.csv")
    book.load()
    while True:
        choice=input("1 记一笔  2 看列表  3 看统计  4 删除  0 退出：").strip()
        if choice =="1":
            try:
                book.add(*Book.parse(input("'id',日期,收入,支出,备注:")))
            except (TypeError,ValueError):
                print("输入格式有问题，请类似于：1 20261030 10 5 一笔交易    的输入")
        elif choice=="2":
            for row in book.top10():
                print(f"{row['id']:>3}  {row['time']}  {row['income']}  {row['expenditure']}  {row['remarks']}     ")
        elif choice=="3":
            book.summary()
        elif choice=="4":
            try:
                print("删除成功" if book.delete(int(input("id: "))) else  "没有这条")
            except ValueError:
                print("请正确输入id")
        elif choice=="0":
            break
        else:
            print("不存在这个选项",choice)
        continue

if __name__=="__main__":
    main()
