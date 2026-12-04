from Books import Book
def main():
    book=Book("out.csv")
    try:
        n=book.load()
        if n==0:
            print("还没有记录，先记一笔")
    except ValueError as e:
        print(e)
        return
    book.load()
    while True:
            choice=input("1 记一笔  2 看列表  3 看统计  4 删除  0 退出：").strip()
            if choice =="1":
                try:
                    ok,msg=book.add(*Book.parse(input("'id',日期,收入,支出,备注:")))
                    print(msg)
                except (TypeError,ValueError):
                    print("输入格式有问题，请类似于：1 20261030 10 5 一笔交易    的输入")
            elif choice=="2":
                rows=book.top10()
                if not rows:
                    print("还没有记录先记一笔")
                for row in rows:
                    print(f"{row['id']:>3}  {row['time']}  {row['income']}  {row['expenditure']}  {row['remarks']}     ")
            elif choice=="3":
                result=book.summary()
                if result is None:
                    print("还没有记录,先记一笔")
                else:
                    income,expenditure,surplus=result
                    print(f"总收入：{income}")
                    print(f"总支出:{expenditure}")
                    print(f"盈余：{surplus}" if surplus>=0 else f"亏损：{surplus}")
            elif choice=="4":
                try:
                    rid=int(input("id:"))
                except ValueError:
                    print("请正确输入id")
                    continue
                ans=book.delete(rid)
                if ans is None:
                    print("文件不存在或为空")
                elif ans:
                    print("删除成功")
                else:
                    print("没有这条")
            elif choice=="0":
                break
            else:
                print("不存在这个选项",choice)
            
    
if __name__=="__main__":
    main()
    