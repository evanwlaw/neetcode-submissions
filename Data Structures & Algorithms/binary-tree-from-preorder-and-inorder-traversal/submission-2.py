# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        """
        preorder create nodes
        inorder to check if we created the subtree
        """
        inorderIdx = {nodeVal : idx for idx, nodeVal in enumerate(inorder)}
        self.preorderIdx = 0

        def dfs(l, r):
            if l > r:
                return None
            
            rootVal = preorder[self.preorderIdx]
            self.preorderIdx += 1

            root = TreeNode(rootVal)
            mid = inorderIdx[rootVal]

            root.left = dfs(l, mid - 1)
            root.right = dfs(mid + 1, r)

            return root
        return dfs(0,len(preorder) - 1)
