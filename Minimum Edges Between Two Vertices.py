from collections import deque


class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        if u == v:
            return 0
        n = len(adj)
        visited = [False] * n
        queue = deque([(u, 0)])
        visited[u] = True
        while queue:
            curr, dist = queue.popleft()
            for neighbor in adj[curr]:
                if neighbor == v:
                    return dist + 1
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append((neighbor, dist + 1))
        return -1
