class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2):
            return False
        f1={}
        for i in range(len(s1)):
            if s1[i] not in f1:
                f1[s1[i]]=1
            else:
                f1[s1[i]]+=1
        win={}
        n=len(s1)
        for i in range(n):
            if s2[i] not in win:
                win[s2[i]]=1
            else:
                win[s2[i]]+=1
        if win==f1:
            return True
        for i in range(n,len(s2)):
            """if s2[i] not in win:
                win[s2[i]]=1
            else:
                win[s2[i]]+=1"""
            win[s2[i]]=win.get(s2[i],0)+1
            og=s2[i-n]
            win[og]-=1
            if win[og]==0:
                del win[og]
            if win==f1:
                return True
        return False
