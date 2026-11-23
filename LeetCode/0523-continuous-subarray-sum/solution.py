class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        n=len(nums)
        """for i in range(n):
            for j in range(i,n):
                s=nums[i:j]
                su=sum(s)
                if su%k==0 and len(s)>=2:
                    return True
        return False"""
        freq={0:-1}
        cs=0
        for i in range(n):
            cs+=nums[i]
            rem=cs%k
            if rem in freq :
                if i-freq[rem]>=2:
                    return True
            if rem not in freq:
                freq[rem]=i
        return False
