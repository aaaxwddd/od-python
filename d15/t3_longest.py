def longest(nums):
    res=set(nums)
    if not nums:return 0
    maxlongest=0
    for i in res:
        if i-1 not in res:
            current_num=i
            current_streak=1

            while current_num+1 in res:
                current_num+=1
                current_streak+=1
            maxlongest=max(maxlongest,current_streak)
    return maxlongest
def longests(nums):
    if not nums:return 0
    n=sorted(set(nums))
    count=maxlongest=1
    for i in range(1,len(n)):
        if n[i]==n[i-1]+1:
            count+=1
        else:
            count=1
        maxlongest=max(maxlongest,count)
    return maxlongest
        

if __name__=="__main__":
    assert longest([100,4,200,1,3,2])==4
    assert longest([0,3,7,2,5,8,4,6,0,1])==9
    assert longest([2])==1
    assert longest([])==0
    print("t3 ok")
