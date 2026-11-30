# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # visibily on right depends on if there is anythign on the right blocking -> need to check if there is a sibling node on the right. -> checkl if parent node has a node.right  -?> BFS recording current node and checking if there is right or left child.  if there is a node.left, only record right node. o(n)
        # invariant= there can only be one node visible at any level 

        queue=deque()
        if root:
            queue.append((root, 0))
        visible=[]
        while queue:
            new =queue.popleft()
            node =new[0]
            level=new[1]
            if queue:
                if queue[0][1] > level: #rigthmost node of that depth
                    visible.append(node.val)
            else:
                visible.append(node.val)
            if node.left:
                queue.append((node.left,level+1))
            if node.right:
                queue.append((node.right, level+1))
        return visible

