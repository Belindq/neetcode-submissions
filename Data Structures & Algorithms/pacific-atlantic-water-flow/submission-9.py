class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atl = set()

        pQueue = deque()
        aQueue = deque()

        final =[]
        for row in range(len(heights)):
            for col in range(len(heights[0])):
                if row==0 or col ==0:
                    pQueue.append((row,col))
                    pacific.add((row,col))
                if row == len(heights)-1 or col == len(heights[0])-1:
                    aQueue.append((row,col))
                    atl.add((row,col))
        print(pQueue, aQueue)
        while pQueue:
            row, col = pQueue.popleft()
            height = heights[row][col]
            if row > 0 and height<= heights[row-1][col] and(row-1,col) not in pacific:
                pQueue.append((row-1,col))
                pacific.add((row-1,col))
            if col > 0 and height<= heights[row][col-1] and (row,col-1) not in pacific:
                pQueue.append((row,col-1))
                pacific.add((row,col-1))
            if row < len(heights) -1 and height<= heights[row+1][col] and(row+1,col) not in pacific:
                pQueue.append((row+1,col))
                pacific.add((row+1,col))
            if col < len(heights[0]) -1 and height<= heights[row][col+1] and (row,col+1) not in pacific:
                pQueue.append((row,col+1))
                pacific.add((row,col+1))
        while aQueue:
            row, col = aQueue.popleft()
            height = heights[row][col]
            if row > 0 and height<= heights[row-1][col] and(row-1,col) not in atl:
                aQueue.append((row-1,col))
                atl.add((row-1,col))
            if col > 0 and height<= heights[row][col-1] and(row,col-1) not in atl:
                aQueue.append((row,col-1))
                atl.add((row,col-1))
            if row < len(heights) -1 and height<= heights[row+1][col] and(row+1,col) not in atl:
                aQueue.append((row+1,col))
                atl.add((row+1,col))
            if col < len(heights[0]) -1 and height<= heights[row][col+1] and(row,col+1) not in atl:
                aQueue.append((row,col+1))
                atl.add((row,col+1))
        for row in range(len(heights)):
            for col in range(len(heights[0])):
                if (row,col) in pacific and (row,col) in atl:
                    final.append([row,col])
        return final
        
