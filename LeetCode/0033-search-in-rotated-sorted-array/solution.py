class Solution:
    def search(self, nums: list[int], target: int) -> int:
        ans=-1
        n=len(nums)
        l=0
        r=n-1
        while l<r:
            m=(l+r)//2
            if nums[m]>nums[r]:
                l=m+1
            elif nums[m]<nums[r]:
                r=m
        pivot=l
        h=pivot
        li=0
        while li<=h:
            m=(li+h)//2
            if nums[m]==target:
                return m
            elif nums[m]>target:
                h=m-1
            else:
                li=m+1
        l1=pivot
        r1=n-1
        while l1<=r1:
            m=(l1+r1)//2
            if nums[m]==target:
                return m
            elif nums[m]>target:
                r1=m-1
            else:
                l1=m+1
        return ans

