from collections import deque


class Solution:
    def findCheapestCost(
        self, V: int, edges: list[list[int]], src: int, dst: int, k: int
    ) -> int:
        if src == dst:
            return 0

        adj = [[] for _ in range(V)]
        for u, v, w in edges:
            adj[u].append((v, w))

        dist = [float("inf")] * V
        dist[src] = 0

        q = deque([(0, src, 0)])

        while q:
            stops, u, cost = q.popleft()
            if stops > k:
                continue

            for v, w in adj[u]:
                if cost + w < dist[v] and stops <= k:
                    dist[v] = cost + w
                    q.append((stops + 1, v, cost + w))

        return -1 if dist[dst] == float("inf") else dist[dst]
