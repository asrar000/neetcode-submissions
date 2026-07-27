class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        number_of_islands=0
        def dfs(i,j):
            if(i<0 or j<0 or i>=len(grid) or j>=len(grid[i]) or
            grid[i][j]!="1"):
                return
            grid[i][j]="0"
            dfs(i+1,j)
            dfs(i-1,j)
            dfs(i,j+1)
            dfs(i,j-1)

       
       
        for i  in range(0,len(grid)):
            for j in range(0,len(grid[i])):
                if grid[i][j]=="1":
                    number_of_islands+=1
                    dfs(i,j)
        
        return number_of_islands