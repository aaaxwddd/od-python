import argparse
import shutil
from pathlib import Path
import logging

RULES={
    "图片":[".jpg",".jpeg",".png",".gif",".bmp"],
    "文档":[".pdf",".docx",".doc",".txt",".md"],
    "表格":[".csv",".xlsx",".xls"],
    "代码":[".py",".js",".html",".css",".java",".sql"],
    "压缩包":[".zip",".rar",".7z",".tar",".gz"]
}

def get_category(suffix):
    if not suffix:
        return "其他"
    suffix=suffix.lower()

    for k,v in RULES.items():
        if suffix in v:
            return k
    return "其他"

def get_safe_path(target_dir,filename):
    target_path=target_dir/filename
    if not target_path.exists():
        return target_path

    stem=target_path.stem
    suffix=target_path.suffix
    counter=1
    while True:
        new_path=target_dir/f"{stem}_{counter}{suffix}"
        if not new_path.exists():
            return new_path
        counter+=1

def process_single_file(f,base_path):
    category=get_category(f.suffix)
    target_dir=base_path/category
    if f.parent.resolve()==target_dir.resolve():
        return False
    return True

def build_parse(argv=None):
    p=argparse.ArgumentParser(description="文件分类整理工具")
    p.add_argument("--src",required=True,help="源文件夹路径")
    p.add_argument("--dry-run",action="store_true",help="试运行")
    return p.parse_args()

def log_init():
    logging.basicConfig(
        filename="organizer.log",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s"
    )

def org_move(path,args):
    count=0
    count_dump=0
    for f in path.rglob("*"):
      #  if f.is_dir(): org_move(Path(f),args)
        if not f.is_file():
            count_dump+=1
            continue 
        if f.parent.name in RULES.keys() or f.parent.name=="其他":
            count_dump+=1
            continue
        category=get_category(f.suffix)

        target_dir=path/category
        process_single_file(f,path)
        if args.dry_run:
            print(f"[试运行] {f.name}->{category}")
            count+=1
        else:
            try:
                target_dir.mkdir(parents=True,exist_ok=True)
                
                safe_target=get_safe_path(target_dir,f.name)
                shutil.move(f,safe_target)

                if safe_target.name!= f.name:
                    logging.info(f"{f.name}->{category}/{safe_target.name}(有重名，已重新命名)")
                else:
                    logging.info(f"{f.name}->{category}")
            except Exception as e:
                logging.info(f"处理：{f.name} 失败：{e}")
    logging.info(f"移动{count}个，跳过{count_dump}个")
    print(f"移动{count}个，跳过{count_dump}个")
    return


def main():
    args=build_parse()
    base_path=Path(args.src)
    log_init()
    if not base_path.exists() or not base_path.is_dir():
        logging.error(f"路径不存在或不是文件夹{base_path}")
        print("路径不存在或不是文件夹")
        return
    org_move(base_path,args)

if __name__=="__main__":
    main()