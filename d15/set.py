def set(nums):
    res={}
    for i in nums:
        if i in res:
            return True
        res[i]=1
    return False

if __name__=="__main__":
    assert set([1,2,3,1])==True
    assert set([1,2,3,4])==False
    assert set([1,1,1,3,3,4,3,2,4,2])==True
    print("set ok")