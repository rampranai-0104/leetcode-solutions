class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        n=len(piles)
        """for k in range(1,max(piles)+1):
            th=0
            for p in piles:
                hs=(p+k-1)//k
                th+=hs
            if th<=h:
                return k"""
        l=1
        r=max(piles)
        ans=0
        while l<=r:
            m=(l+r)//2
            th=0
            for p in piles:
                th+=(p+m-1)//m
            if th<=h:
                ans=m
                r=m-1
            else:
                l=m+1
        return ans
