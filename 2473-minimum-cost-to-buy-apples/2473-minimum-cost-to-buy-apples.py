import heapq

class Solution:
    def minCost(self, n: int, roads: list[list[int]], appleCost: list[int], k: int) -> list[int]:
        graph = [[] for _ in range(n)]
        for u, v, c in roads:
            weight = c * (k + 1)
            graph[u - 1].append((v - 1, weight))
            graph[v - 1].append((u - 1, weight))

        ans = list(appleCost)
        
        pq = [(appleCost[i], i) for i in range(n)]
        heapq.heapify(pq)

        while pq:
            cost, u = heapq.heappop(pq)
            
            # Skip stale entries
            if cost > ans[u]:
                continue
                
            for v, edge_weight in graph[u]:
                new_cost = cost + edge_weight
                if new_cost < ans[v]:
                    ans[v] = new_cost
                    heapq.heappush(pq, (new_cost, v))

        return ans