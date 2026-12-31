class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        st=[]
        ans=prices.copy()
        for i in range(len(prices)):
            while st and prices[i]<=prices[st[-1]]:
                idx=st.pop()
                ans[idx]=prices[idx]-prices[i]
            st.append(i)
        return ans
