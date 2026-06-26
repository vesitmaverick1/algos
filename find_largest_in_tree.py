class TreeNode:
    def __init__(self, value: int):
        self.value = value
        self.left = None
        self.right = None

def find_largest_in_tree(root: TreeNode) -> float:
    """
    Finds the largest number in a binary tree.
    Time Complexity: O(N) where N is the number of nodes in the tree.
    Space Complexity: O(H) where H is the height of the tree (due to the recursion stack).
    """
    # Base Case: If the node is empty, return negative infinity
    if root is None:
        return float('-inf')
    
    # Recursively find the maximum value in the left and right subtrees
    left_max = find_largest_in_tree(root.left)
    right_max = find_largest_in_tree(root.right)
    
    # The largest value at this point is the maximum of:
    # 1. Current node's value
    # 2. Maximum value from the left subtree
    # 3. Maximum value from the right subtree
    return max(root.value, left_max, right_max)

# ==========================================
# Example Usage:
# ==========================================
# Constructing a sample tree:
#        10
#       /  \
#      4    25
#     / \   /
#    8   2 11

root = TreeNode(10)
root.left = TreeNode(4)
root.right = TreeNode(25)
root.left.left = TreeNode(8)
root.left.right = TreeNode(2)
root.right.left = TreeNode(11)

# Find the maximum value
largest_value = find_largest_in_tree(root)
print(f"The largest number in the tree is: {largest_value}")
# Output: 25
