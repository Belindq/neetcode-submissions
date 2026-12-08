class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        #go through each cell, check if the heights are greater or equal to top bottom left and right. check for borders 
        queue=deque()
        final=[]
        for row in range(len(heights)):
            for col in range(len(heights[0])):
                seen=set()
                p=False
                a=False
                height =heights[row][col]
                queue.append((row,col))
                while queue:
                    
                    r,c = queue.popleft()
                    height =heights[r][c]
                    if r==0 or c==0:
                        p=True
                    if r==len(heights)-1 or c==len(heights[0])-1:
                        a = True
                    if r<len(heights)-1 and height>=heights[r+1][c] and (r+1,c) not in seen:
                        queue.append((r+1,c))
                        seen.add((r+1,c))
                    if c<len(heights[0])-1 and height>=heights[r][c+1] and (r,c+1) not in seen:
                        queue.append((r,c+1))
                        seen.add((r,c+1))
                    if r>0 and height>=heights[r-1][c] and (r-1,c) not in seen:
                        queue.append((r-1,c))
                        seen.add((r-1,c))    
                    if c>0 and height>=heights[r][c-1] and (r,c-1) not in seen:
                        queue.append((r,c-1))
                        seen.add((r,c-1) )
                if p and a:
                    final.append([row,col])
        return final
                    




        


