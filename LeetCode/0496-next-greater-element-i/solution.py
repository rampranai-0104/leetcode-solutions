class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        st=[]
        res=[]
        di={}
        for i in range(len(nums2)):
            while st and nums2[i]>st[-1]:
                di[st.pop()]=nums2[i]
            st.append(nums2[i])
        for i in nums1:
            res.append(di.get(i,-1))
        return res

