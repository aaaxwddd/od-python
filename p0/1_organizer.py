import argparse
import logging

logging.basicConfing(
    filename="organizer.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)


p=argparse.ArgumentParser(description="按文件类型归档")

p.add_argument("--src",required=True,help="源文件夹路径")
p.add_argument("--dry-run",action="store_true",help="只打印，不移动")

args=p.parse_args()




if args.dry_run:
    print("试运行，不做改变")
else:
    print(f"正常运行，源文件：{args.src}")
