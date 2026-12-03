class Counter:
    def __init__(self):
        self.data={}
    def add(self,key):
        self.data[key]=self.data.get(key,0)+1
    def top(self,n=3):
        rank=sorted(self.data.items(),key=lambda kv:-kv[1])
        return rank[:n]
    def __str__(self):
        return f"Counter({len(self.data)} keys)"

c=Counter()
for w in ["a","a","b"]:
    c.add(w)
print(c,c.top())
