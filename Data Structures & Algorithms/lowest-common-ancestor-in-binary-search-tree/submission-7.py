# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # bst, invariant is that everything on the left is < than the right, need to keep track of the lowest num starting from root
        # will probably need some sort of search, not sure if bfs or dfs..
        # bfs search, if p and q diverage (no longer on same branch when comparing < or > current node, exit the loop, return the lowest values) o(n) time

        queue = deque()
        pVal = p.val
        qVal = q.val
        minNode = root
        queue.append(root)
        while queue:
            node = queue.popleft()
            if node.val> pVal and node.val > qVal:
                queue.append(node.left)
                mindNode= node
                
            elif node.val< pVal and node.val < qVal:
                queue.append(node.right)
                minNode =node
                
            else:
                return node
        
        return minNode
            