class Solution:
    def fib(self, n: int) -> int:
        return self.fiba(n)
    def fiba(self,n):
        if n==0:
            return 0
        if n==1:
            return 1
        return self.fiba(n-1)+self.fiba(n-2)
