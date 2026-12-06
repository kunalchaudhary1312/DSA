from collections import deque

class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        n = len(adj)
        rev = [[] for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                rev[v].append(u)

        res = []
        for i in range(n):
            visited = [False] * n
            q = deque(rev[i])
            for p in rev[i]:
                visited[p] = True
            ancestors = []
            while q:
                curr = q.popleft()
                ancestors.append(curr)
                for nxt in rev[curr]:
                    if not visited[nxt]:
                        visited[nxt] = True
                        q.append(nxt)
            ancestors.sort()
            res.append(ancestors)

        return res
