import copy
class Solution:

    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        #go through each cell, check if the heights are greater or equal to top bottom left and right. check for borders 
        queuep=deque()
        queuea=deque()
        final=[]
        p=set()
        a=set()
        for row in range(len(heights)):
            for col in range(len(heights[0])):

                if (row==0 or col==0 ):
                    queuep.append((row,col))
                    p.add((row,col))
                    
                if (row==len(heights)-1 or col==len(heights[0])-1 ):
                    queuea.append((row,col))
                    a.add((row,col))
        while queuea:
                    r,c = queuea.popleft()
                    height = heights[r][c]
                    if r<len(heights)-1 and height<=heights[r+1][c] and (r+1,c) not in a :
                        queuea.append((r+1,c))
                        if (r,c) in a:
                            a.add((r+1,c))
                        
                        
                    if c<len(heights[0])-1 and height<=heights[r][c+1] and (r,c+1) not in a :
                        queuea.append((r,c+1))
                        if (r,c) in a:
                            a.add((r,c+1))
                        
                    if r>0 and height<=heights[r-1][c] and (r-1,c) not in a :
                        queuea.append((r-1,c))
                        if (r,c) in a:
                            a.add((r-1,c))
                          
                    if c>0 and height<=heights[r][c-1] and (r,c-1) not in a:
                        queuea.append((r,c-1))
                        if (r,c) in a:
                            a.add((r,c-1))

        while queuep:
                    r,c = queuep.popleft()
                    height = heights[r][c]
                    if r<len(heights)-1 and height<=heights[r+1][c] and (r+1,c) not in p :
                        queuep.append((r+1,c))
                        if (r,c) in p:
                            p.add((r+1,c))
                        
                        
                    if c<len(heights[0])-1 and height<=heights[r][c+1] and (r,c+1) not in p :
                        queuep.append((r,c+1))
                        if (r,c) in p:
                            p.add((r,c+1))
                        
                    if r>0 and height<=heights[r-1][c] and (r-1,c) not in p :
                        queuep.append((r-1,c))
                        if (r,c) in p:
                            p.add((r-1,c))
                          
                    if c>0 and height<=heights[r][c-1] and (r,c-1) not in p:
                        queuep.append((r,c-1))
                        if (r,c) in p:
                            p.add((r,c-1))
                
        for row in range(len(heights)):
            for col in range(len(heights[0])):
                if (row, col) in p and (row,col) in a:
                    final.append([row,col])   
        return final
                    




        


