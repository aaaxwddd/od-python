def prefix(strs):
    if not strs:return ""
    flmaxs=strs[0]
    for i in range(1,len(strs)):
        m=[]
        if len(flmaxs)<=len(strs[i]):
            for j in range(0,len(flmaxs)): 
                if flmaxs[j]==strs[i][j]:
                    m.append(flmaxs[j])
                else:
                    break
        else:
            for j in range(0,len(strs[i])):
                if flmaxs[j]==strs[i][j]:                        m.append(flmaxs[j])
                else:
                    break
        flmaxs="".join(m)
    return flmaxs
if __name__=="__main__":
        # 1. 常规用例：有公共前缀
    a = ["flower", "flow", "flight"]
    r = prefix(a)
    assert r == "fl", (r, a)

    # 2. 无公共前缀
    b = ["dog", "racecar", "car"]
    r = prefix(b)
    assert r == "", (r, b)

    # 3. 只有一个字符串
    c = ["abc"]
    r = prefix(c)
    assert r == "abc", (r, c)

    # 4. 空列表
    d = []
    r = prefix(d)
    assert r == "", (r, d)

    # 5. 某个字符串为空
    e = ["", "b"]
    r = prefix(e)
    assert r == "", (r, e)

    # 6. 某个字符串本身是公共前缀
    f = ["ab", "abc", "abcd"]
    r = prefix(f)
    assert r == "ab", (r, f)

    # 7. 只有一个公共字符
    g = ["acc", "accd", "ad"]
    r = prefix(g)
    assert r == "a", (r, g)

    # 8. 全部相同
    h = ["same", "same", "same"]
    r = prefix(h)
    assert r == "same", (r, h)

    # 9. 前缀在中途断开
    i_case = ["interspecies", "interstellar", "interstate"]
    r = prefix(i_case)
    assert r == "inters", (r, i_case)

    # 10. 首字符就不同
    j = ["a", "b"]
    r = prefix(j)
    assert r == "", (r, j)

    print("t3 ok")