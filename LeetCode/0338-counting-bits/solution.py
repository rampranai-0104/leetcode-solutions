class Solution:
    def countBits(self, n: int) -> list[int]:
        l=[0]*(n+1)
        for i in range(n+1):
            l[i]=self.cb(i)
        return l
    def cb(self,n:int)->int:
        c=0
        while n>0:
            n = n & (n-1)
            c+=1
        return c
