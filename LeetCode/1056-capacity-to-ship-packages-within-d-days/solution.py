class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        l=max(weights)
        r=sum(weights)
        while l<r:
            m=(l+r)//2
            curr=0
            tc=1
            for w in weights:
                if curr+w<=m:
                    curr+=w
                else:
                    tc+=1
                    curr=w
            if tc<=days:
                r=m
            else:
                l=m+1
        return l
