# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def str2tree(self, s: str) -> Optional[TreeNode]:
        paranEnd = {}
        stack = []

        for i, ch in enumerate(s):
            if ch == '(':
                stack.append(i)
            elif ch == ')':
                paranEnd[stack[-1]] = i
                stack.pop()

        def parseInt(idx):
            if idx >= len(s):
                return None

            isNeg = False
            if s[idx] == '-':
                isNeg = True
                idx += 1

            val = 0
            while idx < len(s) and s[idx].isdigit():
                val = val * 10 + int(s[idx])
                idx += 1

            return (-val, idx) if isNeg else (val, idx)

        def buildTree(st, end):
            if st > end:
                return None

            val, st = parseInt(st)
            node = TreeNode(val)

            if st < end and s[st] == '(':
                tend = paranEnd[st]
                node.left = buildTree(st+1, tend-1)
                st = tend+1

            if st < end and s[st] == '(':
                tend = paranEnd[st]
                node.right = buildTree(st+1, tend-1)
                
            return node


        return buildTree(0, len(s)-1)
        