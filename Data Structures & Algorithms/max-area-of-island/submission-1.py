class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        arr=[]
        def dfs(i,j):
            if(i<0 or j<0 or i>=len(grid) or j>=len(grid[i]) or
            grid[i][j]!=1):
                return 0
            grid[i][j]=0
            return(1+dfs(i+1,j)+ dfs(i-1,j)+ dfs(i,j+1)+ dfs(i,j-1))


        for i  in range(0,len(grid)):
            number_of_islands=0
            for j in range(0,len(grid[i])):
                if grid[i][j]==1:
                    arr.append(dfs(i,j))
        if(len(arr)>=1):
            return max(arr)
        else:
            return 0
        