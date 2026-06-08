# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
#
# def diameter(root):
#     if not root:
#         return 0, 0
#
#     lefth, leftd = diameter(root.left)
#     righth, rightd = diameter(root.right)
#
#     curr_height = max(lefth, righth) + 1
#     curr_diameter = max(leftd, rightd, lefth + righth)
#
#     return curr_height, curr_diameter
#
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.left = TreeNode(4)
# root.left.right = TreeNode(5)
#
# print(diameter(root)[1])


def cook(c,s):
    c.sort()
    s.sort()

    child = 0
    cookie = 0

    while c < len(c) and cookie < len(s):
        if c[child] <= s[cookie]:
            child += 1
        cookie += 1
    return child

g = [1, 2, 3]
s = [1, 1]

print(findContentChildren(g, s))