def threesum(nums:list[int])->list[list[int]]:
    n=len(nums)
    nums.sort()
    ans=[]
    for i in range(n-2):
        left=i+1
        right=n-1
        if i>0 and nums[i]==nums[i-1]:
            continue

        while left<right:
            s=nums[i]+nums[left]+nums[right]
            if s>0:
                right-=1
            elif s<0:
                left+=1
            else:
                ans.append([nums[i],nums[left],nums[right]])
                right-=1
                left+=1
                while right>left and nums[left]==nums[left-1]:
                    left+=1
                while right>left and nums[right]==nums[right+1]:
                    right-=1
    return ans

if __name__=="__main__":
    assert threesum([-1,0,1,2,-1,-4])==[[-1,-1,2],[-1,0,1]]
    assert threesum([0,1,1])==[]
    assert threesum([0,0,0])==[[0,0,0]]
    print("t4 ok")