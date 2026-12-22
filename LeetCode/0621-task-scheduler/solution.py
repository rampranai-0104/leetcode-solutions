class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        freq={}
        nl=len(tasks)
        for i in range(nl):
            if tasks[i] not in freq:
                freq[tasks[i]]=1
            else:
                freq[tasks[i]]+=1
        mf=0
        for i in freq:
            mf=max(mf,freq[i])
        mc=0
        for i in freq:
            if freq[i]==mf:
                mc+=1
        ans=((mf-1)*(n+1))+mc
        return max(ans,nl)
