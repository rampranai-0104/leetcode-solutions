class Solution:
    def fourSum(self, nums: list[int], t: int) -> list[list[int]]:
        n=len(nums)
        res=[]
        """for i in range(n):
            a=i+1
            b=n-1
            c=n//2
            s=nums[i]+nums[a]+nums[b]+nums[c]
            while a<b:
                if s==t:
                    res.append([nums[i],nums[a],nums[b],nums[c]])
                elif s<t:
                    a+=1
                else:
                    b-=1
        return res"""
        nums.sort()
        for i in range(n):
            if i>0 and nums[i]==nums[i-1]:
                continue
            for j in range(i+1,n):
                if j>i+1 and nums[j]==nums[j-1]:
                    continue
                l=j+1
                r=n-1
                while l<r:
                    s=nums[i]+nums[j]+nums[l]+nums[r]
                    if s==t:
                        res.append([nums[i],nums[j],nums[l],nums[r]])
                        l+=1
                        r-=1
                        while l<r and nums[l]==nums[l-1]:
                            l+=1
                        while l<r and nums[r]==nums[r+1]:
                            r-=1
                    elif s<t:
                        l+=1
                    else:
                        r-=1
        return res
