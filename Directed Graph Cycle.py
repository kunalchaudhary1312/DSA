class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        n = len(adj)
        state = [0] * n

        def dfs(node: int) -> bool:
            state[node] = 1
            for nxt in adj[node]:
                if state[nxt] == 1:
                    return True
                if state[nxt] == 0 and dfs(nxt):
                    return True
            state[node] = 2
            return False

        for i in range(n):
            if state[i] == 0:
                if dfs(i):
                    return True
        return False
