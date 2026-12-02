class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # naive approach: check the surrondings of each "1", if there is already a 1 i
        # oou like a sudoku approach where we check if theres alreayd a 1 connceted in that row/col? use a queue to store seen and check if prev was 0
        # ok new approach: having a seen set and then traversing through the neighbors of 1s until theres none left to search -> outer loop and inner loop

        seen = set()
        queue=deque()
        num=0
        for  r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] =='1':
                    if (r,c) not in seen:
                        num+=1
                        seen.add((r,c))
                        queue.append((r,c))
                        while queue:
                            rr,cc = queue.popleft()
                            if grid[rr][cc] =='1':
                                if rr>=0 and rr<len(grid)-1 and grid[rr+1][cc] =='1':
                                    if (rr+1,cc) not in seen:
                                        queue.append((rr+1,cc))
                                        seen.add((rr+1,cc))
                                if rr>0  and grid[rr-1][cc] =='1':
                                    if (rr-1,cc) not in seen:
                                        queue.append((rr-1,cc))
                                        seen.add((rr-1,cc))
                                if  cc>=0 and cc < len(grid[0])-1 and grid[rr][cc+1] =='1':
                                    if (rr,cc+1) not in seen:
                                        queue.append((rr,cc+1))
                                        seen.add((rr,cc+1))
                                if  cc>0 and grid[rr][cc-1] =='1':
                                    if (rr,cc-1) not in seen:
                                        queue.append((rr,cc-1))
                                        seen.add((rr,cc-1))

        return num

                            
                                
