class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        adj = defaultdict(list)
        for a, b in pairs:
            adj[a].append(b)
            adj[b].append(a)

        ans = [ch for ch in s]
        visited = [False] * len(s)

        def dfs(u, nodes):
            visited[u] = True
            nodes.append(u)

            for v in adj[u]:
                if not visited[v]:
                    dfs(v, nodes)

        for i in range(len(s)):
            if not visited[i]:
                nodes = []
                dfs(i, nodes)
                chrs = [s[u] for u in nodes]
                
                nodes.sort()
                chrs.sort()
                for i, u in enumerate(nodes):
                    ans[u] = chrs[i]

        return ''.join(ans)
