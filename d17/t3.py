def two_sum(nums:list[int],target:int) ->list[int]:
    left,right=0,len(nums)-1
    while left<right:
        s=nums[right]+nums[left]-target
        if s>0:
            right-=1
        elif s<0:
            left+=1
        else:
            return[left+1,right+1]
    return []

if __name__=="__main__":
    assert two_sum([2,7,11,15],9)==[1,2]
    assert two_sum([2,3,4],6)==[1,3]
    assert two_sum([-1,0],-1)==[1,2]
    print("t3 ok")