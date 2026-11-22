class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        n=len(nums)
        freq={0:1}
        cs=0
        c=0
        for i in range(n):
            cs+=nums[i]
            rem=cs%k
            if rem in freq:
                c+=freq[rem]
            if rem not in freq:
                freq[rem]=1
            else:
                freq[rem]+=1
        return c
