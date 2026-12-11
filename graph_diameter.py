from collections import deque


class Solution:
    def diameter(self, adj: list) -> int:
        n = len(adj)
        if n <= 1:
            return 0

        def bfs(start: int) -> tuple[int, int]:
            dist = [-1] * n
            dist[start] = 0
            q = deque([start])
            farthest_node = start

            while q:
                u = q.popleft()
                if dist[u] > dist[farthest_node]:
                    farthest_node = u
                for v in adj[u]:
                    if dist[v] == -1:
                        dist[v] = dist[u] + 1
                        q.append(v)

            return farthest_node, dist[farthest_node]

        u, _ = bfs(0)
        _, max_edges = bfs(u)
        return max_edges
