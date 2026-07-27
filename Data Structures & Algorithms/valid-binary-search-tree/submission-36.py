class Solution:
    def isValidBST(self, root) -> bool:
        if root is None:
            return True
        lval = root.left.val if root.left is not None else -1000000
        rval = root.right.val if root.right is not None else 1000000
        leftmax = self.findMax(root.left)
        rightmin = self.findMin(root.right)
        if leftmax < root.val < rightmin and self.isValidBST(root.left) and self.isValidBST(root.right) and lval < root.val < rval:
            return True
        return False

    def findMax(self, root):
        if root is None:
            return -100000
        if root.left is None and root.right is None:
            return root.val
        if root.left is None:
            return self.findMax(root.right)
        if root.right is None:
            return self.findMax(root.left)
        return max(root.val, self.findMax(root.left), self.findMax(root.right))
    
    def findMin(self, root):
        if root is None:
            return 1<<63-1
        if root.left is None and root.right is None:
            return root.val
        if root.left is None:
            return self.findMin(root.right)
        if root.right is None:
            return self.findMin(root.left)
        return min(root.val, self.findMin(root.left), self.findMin(root.right))