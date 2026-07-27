class Solution:
    def reverse(self, x: int) -> int:
        x=str(x)
        sub=False
        if(x[0]=="-"):
            sub=True
            x=x[1:]
        j=""
        for i in range(len(x)-1,-1,-1):
            j=j+x[i]
        if(sub):
            if( -int(j)<-2**31):
                return 0
            return -int(j)
        else:
            if(int(j)>2**31):
                return 0
            return int(j)
        

        