# class Solution:
#     def findDistance(self, root: TreeNode | None, p: int, q: int) -> int:
#         if p == q:
#             return 0

#         dist = float('inf')

#         def helper(node):
#             nonlocal dist
#             if not node:
#                 return float('inf')

#             isMatching = False

#             if node.val == p or node.val == q:
#                 isMatching = True

#             lval = helper(node.left)
#             rval = helper(node.right)

#             if isMatching and lval != float('inf'):
#                 dist = lval + 1
            
#             if isMatching and rval != float('inf'):
#                 dist = rval + 1

#             if lval != float('inf') and rval != float('inf'):
#                 dist = lval + rval + 2
            

#             if isMatching:
#                 return 0
#             return lval+1 if lval != float('inf') else rval + 1


#         helper(root)
#         return dist

# Aproach 2
class Solution:
    def findDistance(self, root, p, q):
        def getLca(node, p, q):
            if node is None or node.val == p or node.val == q:
                return node

            l = getLca(node.left, p, q)
            r = getLca(node.right, p, q)

            if l is not None and r is not None: return node
            return l if l is not None else r

        def getDist(node, targetNode):
            if node is None: return float('inf')
            if node.val == targetNode: return 0

            lval = getDist(node.left, targetNode)
            rval = getDist(node.right, targetNode)
            return lval+1 if lval != float('inf') else rval + 1

        lca = getLca(root, p, q)
        dist = getDist(lca, p) + getDist(lca, q)
        return dist
            