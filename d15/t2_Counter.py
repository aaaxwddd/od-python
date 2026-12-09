def Counter(nums,k):
    res={}
    for i in nums:
        res[i]=res.get(i,1)
    top5=sorted(res.items(),key=lambda x:x[1],reverse=True)[:k]
    s=[a for a,v in top5]
    return s

if __name__=="__main__":
    assert Counter([1,1,1,2,2,3],2)==[1,2]
    assert Counter([1],1)==[1]
    assert Counter([1,2,1,2,1,2,3,1,3,2],2)==[1,2]
    print("t2 ok")