class Solution:
    from collections import deque
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0 
        # initialise directions, island counter, rows and cols
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        islands = 0
        ROWS,COLS = len(grid),len(grid[0])
        visited = set()

        #main logic
        # first add it to visited
        # then enqueue the neighbours that are 
        # 1) within bounds 2) not in visited 
        # check they are 1 if so put in visited and bfs
        # if 0 do nothing
        def bfs(r,c):
            visited.add((r,c))
            q = deque()
            q.append([r,c])
            while q:
                cord = q.popleft()
                for d in directions:
                    x = (cord[0]+d[0])
                    y = (cord[1]+d[1])
                    if -1< x < len(grid) and -1< y<len(grid[0]):
                        if (x,y) not in visited:
                            # do the 1 check
                            if grid[x][y] == "1":
                                visited.add((x,y))
                                q.append([x,y])
                                
                    
                




            
        
        # what to do if it is an island
        for a in range(ROWS):
            for b in range(COLS):
                if grid[a][b] == "1" and (a,b) not in visited:
                    bfs(a,b)
                    islands+=1
                    
                
    
    
    
    
    
        return islands