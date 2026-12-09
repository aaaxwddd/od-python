def sortpy(strs):
    m={}
    for i in strs:
        if ''.join(sorted(i)) in m:
            m[''.join(sorted(i))].append(i)
        else:
            m[''.join(sorted(i))]=[i]
    return sorted(m.values())

if __name__=="__main__":
    assert sortpy(["eat","tea","tan","ate","nat","bat"])==[["bat"],["eat","tea","ate"],["tan","nat"]]
    assert sortpy([""])==[[""]]
    assert sortpy(["a"])==[["a"]]
    print("sorted ok")