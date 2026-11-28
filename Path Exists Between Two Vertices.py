from collections import deque


class Solution:
    def checkPath(self, adj: list[list[int]], u: int, v: int) -> bool:
        if u == v:
            return True

        visited = set([u])
        queue = deque([u])

        while queue:
            curr = queue.popleft()
            if curr == v:
                return True

            for neighbor in adj[curr]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return False
