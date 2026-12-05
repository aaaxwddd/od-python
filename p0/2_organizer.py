import argparse
import shutil
import logging
from pathlib import Path

logging.basicConfig(
    filename="organizer_1.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)


p=argparse.ArgumentParser(description="自动按后缀分类")

p.add_argument("--src",required=True,help="源文件夹路径")
p.add_argument("--dry-run",action="store_true",help="试运行，不真移动")

args=p.parse_args()

count=0
base_path=Path(args.src)
m={}
for f in base_path.rglob("*"):
    if f.is_file():
       count+=1
    if not f.is_file() or not f.suffix:
        continue
    target_dir=base_path/f"{f.suffix[1:]}_files"
    m[f.suffix[1:]]=m.get(f.suffix[1:],0)+1
    try:
        if args.dry_run:
            logging.info("[试运行]%s->%s",f.name,target_dir)
        else:
            target_dir.mkdir(parents=True,exist_ok=True)
            shutil.move(f,target_dir/f.name)
            logging.info("move %s -> %s",f.name,target_dir.name)
    except Exception as e:
        logging.error("处理文件 %s 失败:%s",f.name,e)

print(f"一共{count}个文件")
for k,v in sorted(m.items(),key=lambda x:x[1],reverse=True)[:5]:
    print(f"{k}: {v}")