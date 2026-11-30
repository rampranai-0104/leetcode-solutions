class Solution:
    def trap(self, nums: list[int]) -> int:
        n=len(nums)
        l=[0]*n
        r=[0]*n
        l=nums[0]
        r[n-1]=nums[n-1]
        """
        for i in range(1,n):
            l[i]=max(nums[i],l[i-1])"""
        for i in range(n-2,-1,-1):
            r[i]=max(nums[i],r[i+1])
        s=0
        for i in range(n):
            l=max(l,nums[i])
            cs=min(l,r[i])-nums[i]
            s+=cs
        return s
