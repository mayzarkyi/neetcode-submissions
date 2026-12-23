# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        #isbalanced = T/F, depth of the tree = int

        def dfs(root): 
            if not root: 
                return [True, 0] # for empty tree, height is 0
            
            #from left and right subtree, is it balanced? 
            left = dfs(root.left)
            right = dfs(root.right)
            
            # from the root node, is it balanced? 
            balanced = left[0] and right[0] and abs(left[1] - right[1]) <= 1
            
            return [balanced, 1+ max(left[1], right[1])]
        
        return dfs(root)[0]


        