class Solution:
    def climbStairs(self, n: int) -> int:
        prev2=1
        prev1=2
        if(n<=2):
            return  n
        for i in range(2,n):
            current=prev1+prev2
            prev2=prev1
            prev1=current 
        return current
        
            