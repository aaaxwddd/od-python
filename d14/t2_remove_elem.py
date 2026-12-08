def remove_elem(nums,val)->int:
    if not nums or val is None:
        return 0
    n=len(nums)
    slow=fast=0
    while fast<n:
        if nums[fast]!=val:
            nums[slow]=nums[fast]
            slow+=1
        fast+=1
    return slow

if __name__=="__main__":
    a = [3,2,2,3]
    k = remove_elem(a,3)
    assert k == 2 and a[:2] == [2, 2],(k,a)

    b = [0,1,2,2,3,0,4,2]
    k = remove_elem(b,2)
    assert k == 5 and b[:5] == [0,1,3,0,4], (k, b)

    print("t2 ok")
