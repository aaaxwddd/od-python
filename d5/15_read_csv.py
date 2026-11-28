import csv
from pathlib import Path

def read_csv(f):
    num=0
    count=0
    with open(f,newline="",encoding="utf-8") as s:
        reader=csv.DictReader(s,restkey="意外值",restval='0')
        for row in reader:
            print(row["name"],row["score"])
            try:
                score=int(row["score"])
            except (TypeError,ValueError):
                print(f"跳过无效分数：{row}")
                continue
            count+=1
            num+=score
    if count:
        print(f"{num/count:.2f}")
    else:
        print("无数据")
def main():
    base=Path(__file__).resolve().parent
    read_csv(base/'score.csv')

if __name__=="__main__":
    main()
