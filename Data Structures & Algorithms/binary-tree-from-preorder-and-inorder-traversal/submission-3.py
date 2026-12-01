# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        """
        create nodes in preorder
        use inorder to make sure we create the subtree
        """
        inorderIdx = {nodeVal : i for i, nodeVal in enumerate(inorder)}
        self.preorderIdx = 0

        def dfs(l, r):
            if l > r:
                return None
            
            rootVal = preorder[self.preorderIdx] # build node val
            self.preorderIdx += 1
            
            root = TreeNode(rootVal)
            inorderMid = inorderIdx[rootVal]

            root.left = dfs(l, inorderMid - 1)
            root.right = dfs(inorderMid + 1, r)
            return root
        return dfs(0,len(preorder) - 1)