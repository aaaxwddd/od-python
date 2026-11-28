def read_file(path):
    try:
        with open(path,encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"人话就是：文件不存在->{path}")
        return None

def to_int(s):
    try:
       return int(s)
    except ValueError:
        print(f"人话就是：'{s}'不能转成整数")
        return None

read_file("不存在的文件.txt")
to_int("abc")
