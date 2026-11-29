import csv
import json
from pathlib import Path

def read_csv_write_result(f):
    rows=[]
    total=0
    count=0
    skipped=0
    max=0
    min=101

    with open(f,newline="",encoding="utf-8") as f:
        reader=csv.DictReader(f,restkey="extra",restval=0)
        for cow in reader:
            print(cow["name"],cow["score"])
            score=cow["score"]
            try:
                score_int=int(cow["score"])
            except (TypeError,ValueError):
                score_int=None
                skipped+=1
                continue
            if max<score_int:
                max=score_int

            if min>score_int:
                min=score_int
            rows.append({
                "name":cow["name"],
                "score":score_int,
                "row_score":score
            })

            if score_int is not None:
                total+=score_int
                count+=1
    top3=sorted(rows,key=lambda r:r["score"],reverse=True)[:3]
    print(f"有{skipped}行被跳过")
    print(f"读取了{count}行")
    print(f"平均数是:{total/count if count else None:.2f}")
    result={
        "rows":rows,
        "count":count,
        "total":total,
        "average":total/count if count else None,
        "max":max,
        "min":min,
        "top3":top3,
    }
    return result

def write_json(data,path):
    with open(path,'w',encoding='utf-8') as f:
        json.dump(data,f,ensure_ascii=False,indent=2)
    print(f"已写入：{path}")

def read_json(path):
    with open(path,encoding='utf-8') as f:
        return json.load(f)


def main():
    base=Path(__file__).resolve().parent
    result=read_csv_write_result(base/"score.csv")

    json_path=base/"result.json"
    write_json(result,json_path)

    loaded=read_json(json_path)

    """
    print("\n====验证结果====")
    print("类型:",type(loaded))
    print("keys:",list(loaded.keys()))
    print("count:",loaded["count"])
    print("total:",loaded["total"])
    print("average:",loaded["average"])
    """
    
    print("max:",loaded["max"])
    print("min:",loaded["min"])
    for row in loaded["top3"]:
        print(row["name"],row["score"])
    print("top3",loaded["top3"])
    print("\n每一行：")
    for i,row in enumerate(loaded["rows"],1):
        print(f"    {i}.{row}")
    
    print("\n与原数据一致：",loaded==result)

if __name__=="__main__":
    main()
