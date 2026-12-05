import argparse,logging
from pathlib import Path

def parse_args():
    p=argparse.ArgumentParser(description="把文件按类型归档")
    p.add_argument("--src",required=True)
    p.add_argument("--dry-run",action="store_true")
    return p.parse_args()

def scan(src):
    return [f for f in Path(src).rglob("*") if f.is_file()]

if __name__=="__main__":
    args=parse_args()
    files=scan(args.src)
    print(f"共{len(files)}个文件，dry_run={args.dry_run}")
