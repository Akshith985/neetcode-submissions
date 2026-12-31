# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        result: list[int] = []
        dummy = TreeNode(0, left=root)
        curr: TreeNode | None = dummy

        while curr is not None:
            if curr.left is None:
                curr = curr.right
            else:
                pred = curr.left
                while pred.right is not None and pred.right is not curr:
                    pred = pred.right

                if pred.right is None:
                    pred.right = curr
                    curr = curr.left
                else:
                    pred.right = None
                    self._append_reversed_path(curr.left, pred, result)
                    curr = curr.right

        return result

    @staticmethod
    def _reverse_right_spine(start: TreeNode, end: TreeNode) -> None:
        prev: TreeNode | None = None
        node: TreeNode | None = start
        stop = end.right
        while node is not stop:
            nxt = node.right
            node.right = prev
            prev = node
            node = nxt

    def _append_reversed_path(
        self, start: TreeNode, end: TreeNode, result: list[int]
    ) -> None:
        self._reverse_right_spine(start, end)
        node: TreeNode | None = end
        while True:
            result.append(node.val)
            if node is start:
                break
            node = node.right
        self._reverse_right_spine(end, start)