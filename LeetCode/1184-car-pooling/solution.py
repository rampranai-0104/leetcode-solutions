class Solution:
    def carPooling(self, trips: list[list[int]], capacity: int) -> bool:
        freq={}
        for i in trips:
            p,s,e=i
            freq[s]=freq.get(s,0)+p
            freq[e]=freq.get(e,0)-p
        l=sorted(freq.keys())
        curr=0
        for i in l:
            curr=curr+freq[i]
            if curr>capacity:
                return False
        return True
