"""
def two_sum(nums, target):
    num=[]
    for i,v in enumerate(nums):
        if target-v in nums[i+1:] or target-v in nums[0:i]:
            if i not in num:
                num.append(i)
    return num         
"""

def two_sum(nums, target):
    res={}
    for i,v in enumerate(nums):
        need=target-v
        if need in res:
            return [res[need],i]
        res[v]=i
    return []


def normalize(result):
    """把返回的下标统一排序，方便和期望值比较（忽略顺序）"""
    return sorted(result)


if __name__ == "__main__":
    # 1. 常规用例
    a = [2, 7, 11, 15]
    r = two_sum(a, 9)
    assert normalize(r) == [0, 1], (r, a, 9)

    # 2. 答案在末尾
    b = [3, 2, 4]
    r = two_sum(b, 6)
    assert normalize(r) == [1, 2], (r, b, 6)

    # 3. 同一个元素不能用两次 -> 两个相同元素
    c = [3, 3]
    r = two_sum(c, 6)
    assert normalize(r) == [0, 1], (r, c, 6)

    # 4. 包含负数
    d = [-1, -2, -3, -4, -5]
    r = two_sum(d, -8)
    assert normalize(r) == [2, 4], (r, d, -8)

    # 5. 包含 0
    e = [0, 4, 3, 0]
    r = two_sum(e, 0)
    assert normalize(r) == [0, 3], (r, e, 0)

    # 6. 目标为 0
    f = [0, 0]
    r = two_sum(f, 0)
    assert normalize(r) == [0, 1], (r, f, 0)

    # 7. 答案在开头
    g = [1, 2, 3, 4]
    r = two_sum(g, 3)
    assert normalize(r) == [0, 1], (r, g, 3)

    # 8. 大数字
    h = [1000000, 500000, 500000]
    r = two_sum(h, 1000000)
    assert normalize(r) == [1, 2], (r, h, 1000000)

    # 9. 只有两个元素
    i_case = [1, 2]
    r = two_sum(i_case, 3)
    assert normalize(r) == [0, 1], (r, i_case, 3)

    print("t4 ok")