class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        ans=self.powerof2(n)
        return ans
    def powerof2(self,n):
        if n==1:
            return True
        if n<=0:
            return False
        return self.powerof2(n//2) if n%2==0 else False
