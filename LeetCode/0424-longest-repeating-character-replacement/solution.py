class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n=len(s)
        freq={}
        l=0
        mf=0
        ans=0
        for i in range(n):
            freq[s[i]]=freq.get(s[i],0)+1
            mf=max(mf,freq[s[i]])
            while (i-l+1)-mf >k:
                freq[s[l]]-=1
                l+=1
            ans=max(ans,i-l+1)
        return ans
