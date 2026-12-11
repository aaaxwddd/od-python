def move_0(nums):
    fast=slow=0
    for fast in range(len(nums)):
        if nums[fast]!=0:
            nums[slow]=nums[fast]
            slow+=1
    for i in range(slow,len(nums)):
        nums[i]=0
    return nums

if __name__=="__main__":
    assert move_0([0,1,0,3,12])==[1,3,12,0,0]
    assert move_0([0])==[0]
    assert move_0([1,2,3])==[1,2,3]
    print("t1 ok")
        
