class Solution:
    def splitPainting(self, segments: list[list[int]]) -> list[list[int]]:
        map={}
        for seg in segments:
            s,e,c=seg
            map[s]=map.get(s,0)+c
            map[e]=map.get(e,0)-c
        points=sorted(map)
        curr=0
        i=0
        res=[]
        while i <len(points):
            curr+=map[points[i]]
            if i < len(points)-1:
                if curr>0:
                    res.append([points[i],points[i+1],curr])
            i+=1
        return res
