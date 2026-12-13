class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        l=1
        r=max(nums)
        while l<r:
            m=(l+r)//2
            tot=0
            for i in nums:
                tot+=(i+m-1)//m
            if tot<=threshold:
                r=m
            else:
                l=m+1
        return l
