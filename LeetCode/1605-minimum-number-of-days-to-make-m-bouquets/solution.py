class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        l=min(bloomDay)
        r=max(bloomDay)
        while l<r:
            mid=(l+r)//2
            c=0
            b=0
            for i in bloomDay:
                if i<=mid:
                    c+=1
                else:
                    c=0
                if c==k:
                    b+=1
                    c=0
            if b>=m:
                r=mid
            else:
                l=mid+1
        return -1 if m*k > len(bloomDay) else l
