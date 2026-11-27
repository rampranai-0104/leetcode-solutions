class Solution:
    def threeSumClosest(self, nums: list[int], t: int) -> int:
        n=len(nums)
        nums.sort()
        ans=nums[0]+nums[1]+nums[2]
        for i in range(n):
            j=i+1
            k=n-1
            while j<k:
                curr=nums[i]+nums[j]+nums[k]
                if abs(curr-t) < abs(ans-t):
                    ans=curr
                if curr<t:
                    j+=1
                else:
                    k-=1
        return ans
