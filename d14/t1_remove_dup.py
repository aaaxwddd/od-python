def remove_duplicates(nums):
    if not nums:
        return 0
    slow=fast=1
    n=len(nums)
    while fast<n:
        if nums[fast]!=nums[fast-1]:
            nums[slow]=nums[fast]
            slow+=1
        fast+=1
    return slow

if __name__=="__main__":
    a = [1, 1, 2]
    k = remove_duplicates(a)
    assert k == 2 and a[:2] == [1, 2],(k,a)

    b = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = remove_duplicates(b)
    assert k == 5 and b[:5] == [0, 1, 2, 3, 4], (k, b)

    print("t1 ok")
