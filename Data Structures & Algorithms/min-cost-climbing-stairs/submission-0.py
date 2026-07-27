class Solution:
    def __init__(self):
        self.dp=[-1]*100

    def minCostClimbingStairs(self, cost: List[int]) -> int:
        self.dp[0]=cost[0]
        self.dp[1]=cost[1]
        for i in range(2,len(cost)):
            if(i==len(cost)-1):
                self.dp[i]=min(cost[i]+self.dp[i-2],self.dp[i-1])
            else:
                self.dp[i]=cost[i]+min(self.dp[i-1],self.dp[i-2])
        return self.dp[len(cost)-1]

        