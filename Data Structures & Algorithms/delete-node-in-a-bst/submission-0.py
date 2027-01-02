# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        parent: TreeNode | None = None
        curr = root

        while curr is not None and curr.val != key:
            parent = curr
            if key < curr.val:
                curr = curr.left
            else:
                curr = curr.right

        if curr is None:
            return root

        if curr.left is None:
            replacement = curr.right
        elif curr.right is None:
            replacement = curr.left
        else:
            succ = curr.right
            while succ.left is not None:
                succ = succ.left
            succ.left = curr.left
            replacement = curr.right

        if parent is None:
            return replacement
        if parent.left is curr:
            parent.left = replacement
        else:
            parent.right = replacement

        return root
        