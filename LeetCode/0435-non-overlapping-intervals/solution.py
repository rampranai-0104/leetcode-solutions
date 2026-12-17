class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        n=len(intervals)
        c=0
        intervals.sort(key=lambda x:x[1])
        """for i in range(n):
            for j in range(n-i-1):
                if intervals[j][1]>intervals[j+1][1]:
                    temp=intervals[j]
                    intervals[j]=intervals[j+1]
                    intervals[j+1]=temp"""
        pe=intervals[0][1]
        for i in range(1,n):
            if intervals[i][0]>=pe:
                    pe=intervals[i][1]
            else:
                c+=1
        return c
