class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # queue the surrondings of rotten banana (r-1,c) r+1,c) and (r, c-1) (r,c+1), for every second (max is the total num of cells), we pop and check as rotten until no more 1s adjacent
        #how ot handle concurrent rotten bananas?
        queue = deque()
        x=0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c]==2:
                    queue.append((r, c,0))
        while queue:
                    rr, cc, xx = queue.popleft()                   
                    if rr<len(grid)-1 and grid[rr+1][cc]== 1:
                        queue.append((rr+1, cc,xx+1))
                        grid[rr+1][cc]=2
                    if cc<len(grid[0])-1 and grid[rr][cc+1]== 1:
                        queue.append((rr,cc+1,xx+1))
                        grid[rr][cc+1]=2
                    if rr>0 and grid[rr-1][cc]== 1:
                        queue.append((rr-1,cc,xx+1))
                        grid[rr-1][cc]=2
                    if cc>0 and grid[rr][cc-1]== 1:
                        queue.append((rr,cc-1,xx+1))
                        grid[rr][cc-1]=2
                    x=xx

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    return -1
        return x

