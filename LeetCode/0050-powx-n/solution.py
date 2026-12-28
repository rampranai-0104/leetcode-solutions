class Solution:
    def myPow(self, x: float, n: int) -> float:
        a=abs(n)
        def rec(n):
            if n==0:
                return 1
            t=rec(n//2)
            if n%2==0:
                return t*t
            else:
                return x*t*t
        ans=rec(a)
        return 1/ans if n<0 else ans

