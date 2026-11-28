# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self, good=0):
        self.good = 0
    def goodNodes(self, root: TreeNode) -> int:
        return self.process(root, root.val, self.good)
    def process(self, node: Treenode, maxVal: int, good: int) -> int:
        x=0
        if node is None:
            return 0
        if node.val >=maxVal:
            good +=1
            x+=1
            maxVal = node.val

        return  x+ self.process(node.left, maxVal, good) + self.process(node.right, maxVal, good)

        

        