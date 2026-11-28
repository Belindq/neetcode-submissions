# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self, good=0):
        self.goodCount = 0
    def goodNodes(self, root: TreeNode) -> int:
        return self.process(root, root.val, self.goodCount)
    def process(self, node: Treenode, maxVal: int, goodCount: int) -> int:
        isGood=0
        if node is None:
            return 0
        if node.val >=maxVal:
            goodCount +=1
            isGood+=1
            maxVal = node.val
        return  isGood + self.process(node.left, maxVal, goodCount) + self.process(node.right, maxVal, goodCount)

        

        