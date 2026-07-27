class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        def change(m,n):
            if(matrix[m][n]!=0):
                matrix[m][n]=0
                already_done.append([m,n])
            
        already_done=[]
        for i in range(0,len(matrix)):
            for j in range(0,len(matrix[i])):
                if(matrix[i][j]==0 and [i,j] not in already_done):
                    for l in range(j,len(matrix[i])):
                        if([i,l] not in already_done):
                            change(i,l)
                    for l in range(j,-1,-1):
                        if([i,l] not in already_done):
                            change(i,l)
                    for l in range(i,len(matrix)):
                        if([l,j] not in already_done):
                            change(l,j)
                    for l in range(i,-1,-1):
                        if([l,j] not in already_done):
                            change(l,j)
                    
                    
                
        print(matrix)