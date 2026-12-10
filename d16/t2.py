def minSubArrylen(target:int,nums:list[int])->int:
    left=0
    window_sum=0
    ans=float('inf')
    for right in range(len(nums)):
        window_sum+=nums[right]
        while window_sum>=target:
            ans=min(ans,right-left+1)
            window_sum-=nums[left]
            left+=1

    return ans if ans!=float('inf') else 0

if __name__=="__main__":
    assert minSubArrylen(7,[2,3,1,2,4,3])==2
    assert minSubArrylen(4,[1,4,4])==1
    assert minSubArrylen(11,[1,1,1,1,1,1,1,1])==0
    print("t2 ok")