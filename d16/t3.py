from collections import Counter
def findAnagrams(s:str,p:str)->list[int]:
    cnt_p=Counter(p)
    cnt_s=Counter()
    ans=[]
    for right,x in enumerate(s):
        cnt_s[x]=cnt_s.get(x,0)+1
        left=right-len(p)+1
        if left<0:
            continue
        if cnt_s==cnt_p:
            ans.append(left)
        cnt_s[s[left]]-=1
    return ans

if __name__=="__main__":
    assert findAnagrams("cbaebabacd","abc")==[0,6]
    assert findAnagrams("abab","ab")==[0,1,2]
    assert findAnagrams("edrftgikwdefrguhjwsderfgthyuuj","fr")==[2,11,21]
    print("t3 ok")