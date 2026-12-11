def doublex(nums):
    left,right=0,len(nums)-1
    ans=[]
    while left<=right:
        a,b=nums[left]**2,nums[right]**2
        if a<=b:
            ans.append(b)
            right-=1
        else:
            ans.append(a)
            left+=1
    return ans[::-1]

if __name__=="__main__":
    assert doublex([-4,-1,0,3,10])==[0,1,9,16,100]
    assert doublex([-7,-3,2,3,11])==[4,9,9,49,121]
    print("t2 ok")

