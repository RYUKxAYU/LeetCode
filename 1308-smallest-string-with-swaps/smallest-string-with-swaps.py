class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        N=len(s)
        parent=list(range(N))
        def ufind(a):
            if parent[a]!=a:
                parent[a]=ufind(parent[a])
            return parent[a]
        def union(a,b):
            parent[ufind(a)]=ufind(b)
            
        for a,b in pairs:
            union(a,b)
        
        group_i=defaultdict(list)
        group_ch=defaultdict(list)

        for i in range(N):
            group=ufind(i)
            group_i[group].append(i)
            group_ch[group].append(s[i])
        res=['']*N

        for g in group_i.keys():
            idx=sorted(group_i[g])
            chrs=sorted(group_ch[g])
            for i,c in zip(idx,chrs):
                res[i]=c
        return "".join(res)

        