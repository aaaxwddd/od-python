def longthOfLongestSubstring(s:str)->int:
    if not s:return 0
    longest=0
    left=0
    res={}
    for right,x in enumerate(s):
        if x in res and res[x]>=left:
            left=res[x]+1
        longest=max(longest,right-left+1)
        res[x]=right
    return longest

def ml(s:str)->int:
    occ=set()
    n=len(s)
    left=ans=0
    for i in range(n):
        if i!=0:
            occ.remove(s[i-1])
        while left<n and s[left] not in occ:
            occ.add(s[left])
            left+=1
        ans=max(ans,left-i+1)
    return ans


if __name__=="__main__":
    assert longthOfLongestSubstring("abcabcbb")==3
    assert longthOfLongestSubstring("bbbbb")==1
    assert longthOfLongestSubstring("pwwkew")==3
    print("t1 ok")