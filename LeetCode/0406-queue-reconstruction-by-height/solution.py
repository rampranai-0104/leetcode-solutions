class Solution:
    def reconstructQueue(self, people: list[list[int]]) -> list[list[int]]:
        n=len(people)
        people.sort(key=lambda x: (-x[0],x[1]))
        q=[]
        for i in range(n):
            per=people[i]
            k=per[1]
            q.append(per)
            j=len(q)-1
            while j>k:
                q[j]=q[j-1]
                j-=1
            q[k]=per
        return q
