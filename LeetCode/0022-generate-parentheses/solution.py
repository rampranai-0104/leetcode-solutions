class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res=[]
        self.solve(n,0,0,'',res)
        return res
    def solve(self,n,op,close,idx,res):
        if len(idx)==2*n:
            res.append(idx)
            return
        if op<n:
            self.solve(n,op+1,close,idx+'(',res)
        if close<op:
            self.solve(n,op,close+1,idx+')',res)
