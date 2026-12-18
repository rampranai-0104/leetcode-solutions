class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        n=len(points)
        points.sort(key=lambda x:x[1])
        ar=1
        e=points[0][1]
        for i in range(1,n):
            if points[i][0]>e:
                ar+=1
                e=points[i][1]
            else:
                continue
        return ar
