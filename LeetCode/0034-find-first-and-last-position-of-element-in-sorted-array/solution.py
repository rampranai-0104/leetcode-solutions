class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        n=len(nums)
        l=0
        r=n-1
        ans=-1
        a=-1
        while l<=r:
            m=(l+r)//2
            if nums[m]==target:
              return [self.ff(nums,target),self.fl(nums,target)]
            elif nums[m]<target:
                l=m+1
            else:
                r=m-1
        return [-1,-1]

    def ff(self,nums,t):
        l=0
        r=len(nums)-1
        ans=-1
        while l<=r:
            m=(l+r)//2
            if nums[m]==t:
                ans=m
                r=m-1
            elif nums[m]>t:
                r=m-1
            else:
                l=m+1
        return ans
    def fl(self,nums,t):
        l=0
        ans=-1
        r=len(nums)-1
        while l<=r:
            m=(l+r)//2
            if nums[m]==t:
                ans=m
                l=m+1
            elif nums[m]<t:
                l=m+1
            else:
                r=m-1
        return ans
