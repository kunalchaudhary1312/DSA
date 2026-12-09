import heapq


class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        n = len(adj)
        ans = float("inf")

        for u in range(n):
            dist = [float("inf")] * n
            parent = [-1] * n
            dist[u] = 0
            pq = [(0, u)]

            while pq:
                d, curr = heapq.heappop(pq)
                if d > dist[curr]:
                    continue

                for nxt, w in adj[curr]:
                    if dist[curr] + w < dist[nxt]:
                        dist[nxt] = dist[curr] + w
                        parent[nxt] = curr
                        heapq.heappush(pq, (dist[nxt], nxt))
                    elif nxt != parent[curr] and nxt != u:
                        ans = min(ans, dist[curr] + dist[nxt] + w)

        return int(ans) if ans != float("inf") else -1
