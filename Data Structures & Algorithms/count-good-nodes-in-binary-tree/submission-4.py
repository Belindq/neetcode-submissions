# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        good=0
        queue=deque()
        maxVal=root.val
        queue.append((root,maxVal))

        while queue:

            entry = queue.popleft()
            node = entry[0]
            maxVal = entry[1]
            if node is None:
                continue
            if node.val >=maxVal:
                good+=1
                maxVal=node.val
            queue.append((node.left, maxVal))
            queue.append((node.right, maxVal))
            

        return good

        

        