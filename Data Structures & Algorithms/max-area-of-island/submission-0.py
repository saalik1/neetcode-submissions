class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0
        rows,cols  = len(grid),len(grid[0])
        d = [[1,0],[0,1],[-1,0],[0,-1]]
        max_area = 0
        visited = set()

        # dfs
        def dfs(r,c):
            
            if (r<0 or r==rows 
            or c<0 or c==cols 
            or (r,c) in visited 
            or grid[r][c] == 0):
                return 0
            
            visited.add((r,c))
            return (1 + 
                        dfs(r+d[0][0],c+d[0][1]) + 
                        dfs(r+d[1][0],c+d[1][1]) +
                        dfs(r+d[2][0],c+d[2][1]) +
                        dfs(r+d[3][0],c+d[3][1]) 
                        )
        
        for r in range(rows):
            for c in range(cols):
               x = dfs(r,c)
               if x>max_area:
                max_area = x
        return max_area




        
        

        
        




