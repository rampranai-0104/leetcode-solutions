class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        """if f!=l:
        freq={}
        for book in bookings:
            f,l,s=book
                freq[f]=freq.get(f,0)+s
                freq[l]=freq.get(l,0)+s
            else:
            while f<=l:
                freq[f]=freq.get(f,0)+s
                f+=1
        #freq=sorted(freq.keys())
        l=[]
        for i in range(1,n+1):
            l.append(freq.get(i,0))
        return l
                freq[f]=freq.get(f,0)+s"""
        d=[0]*(n+1)
        for book in bookings:
            f,l,s=book
            d[f-1]+=s
            d[l]-=s
        ans=[0]*(n)
        ans[0]=d[0]
        for i in range(1,n):
            ans[i]=ans[i-1]+d[i]
        return ans
