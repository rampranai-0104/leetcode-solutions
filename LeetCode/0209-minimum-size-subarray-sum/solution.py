class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        n=len(nums)
        ans=float('inf')
        """or i in range(n):
            curr=0
            for j in range(i,n):
                #s=sum(nums[i:j+1])
                curr=curr+nums[j]
                if curr>=target:
                    ans=min(ans,j-i+1)"""
        l=0
        curr=0
        for i in range(n):
            curr+=nums[i]
            while curr>=target:
                ans=min(ans,i-l+1)
                curr-=nums[l]
                l+=1
        return 0 if ans==float('inf') else ans
        
