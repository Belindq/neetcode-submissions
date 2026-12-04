"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
                #create a defaultdict of each og node and their clone, which is our seen, and then queue the og node and its neighbors that havent been seen yet, then add to clones list
        clones = []
        seen = defaultdict(Node)
        queue=deque()
        if node:
            root=Node(node.val)
            queue.append(node)
            seen[node]=root
            clones.append(root)
        else:
            return None

        while queue:
            curr = queue.popleft()
            currClone=seen[curr]
            for n in curr.neighbors:
                if n not in seen:
                    queue.append(n)
                    new = Node(n.val)
                    seen[n]=new
                    clones.append(new)
                else: 
                    new = seen[n]
                currClone.neighbors.append(new)
        return root
        