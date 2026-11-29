# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # bst, invariant is that - All values in its left subtree are strictly smaller than its value, All values in its right subtree are strictly greater than its value. 
        #  search, if p and q diverage (no longer on same branch when comparing < or > current node, exit the loop, return the node) o(n) time

        queue = deque()
        pVal = p.val
        qVal = q.val
        minNode = root
        node =root
        while True:
            if node.val> pVal and node.val > qVal:
                mindNode= node
                node=node.left
                
            elif node.val< pVal and node.val < qVal:
                mindNode= node
                node=node.right
                
            else:
                return node
        
        return minNode
            