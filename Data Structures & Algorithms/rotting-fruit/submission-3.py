class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue=deque()
        seen = set()
        x=0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 2:
                    queue.append((row,col,x))
        print(queue)
        
        while queue:
            r,c, x = queue.popleft()
            
            if r<len(grid)-1 and grid[r+1][c]==1 and (r+1,c) not in seen:
                queue.append((r+1,c,x+1))
                seen.add((r+1,c))
                grid[r+1][c]=2
            if c<len(grid[0])-1 and grid[r][c+1]==1 and (r,c+1) not in seen:
                queue.append((r,c+1,x+1))
                seen.add((r,c+1))
                grid[r][c+1]=2    
            if r>0 and grid[r-1][c]==1 and (r-1,c) not in seen:
                queue.append((r-1,c,x+1))
                seen.add((r-1,c))
                grid[r-1][c]=2
            if c>0 and grid[r][c-1]==1 and (r,c-1) not in seen:
                queue.append((r,c-1,x+1))
                seen.add((r,c-1))
                grid[r][c-1]=2 

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    return -1
        return x      

