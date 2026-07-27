# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode,min_int = float('-inf')) -> int:
        if(root is None):
            return 0
        
        elif(root.val>=min_int):
                min_int=root.val
                return 1+self.goodNodes(root.left,min_int)+self.goodNodes(root.right,min_int)
        return self.goodNodes(root.left,min_int)+self.goodNodes(root.right,min_int)
            
