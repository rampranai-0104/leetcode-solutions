class Solution:
    def maxLevel(self, x: int, fr: int, sr: int, t: int) -> int:
        for i in range(100):
            if x==100:
                break
            if x<70:
                if t<fr:
                    break
                x+=1
                t-=fr
            else:
                #sr-=1
                if t<sr:
                    break
                x+=1
                t-=sr  
        return x
