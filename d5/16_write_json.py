import csv
import json
from pathlib import Path

def read_csv_write_result(f):
    rows=[]
    total=0
    count=0

    with open(f,newline="",encoding="utf-8") as f:
        reader=csv.DictReader(f,restkey="extra",restval=0)
        for cow in reader:
            print(cow["name"],cow["score"])
            score=cow["score"]
            try:
                score_int=int(cow["score"])
            except (TypeError,ValueError):
                score_int=None
                continue
            rows.append({
                "name":cow["name"],
                "score":score_int,
                "row_score":score
            })

            if score_int is not None:
                total+=score_int
                count+=1
    result={
        "rows":rows,
        "count":count,
        "total":total,
        "average":total/count if count else None,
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

    print("\n====验证结果====")
    print("类型:",type(loaded))
    print("keys:",list(loaded.keys()))
    print("count:",loaded["count"])
    print("total:",loaded["total"])
    print("average:",loaded["average"])
    print("\n每一行：")
    for i,row in enumerate(loaded["rows"],1):
        print(f"    {i}.{row}")
    
    print("\n与原数据一致：",loaded==result)

if __name__=="__main__":
    main()
