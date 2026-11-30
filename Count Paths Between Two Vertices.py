import sys

sys.setrecursionlimit(200000)


class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        mod = 10**9 + 7
        n = len(adj)
        memo = [-1] * n

        def dfs(curr: int) -> int:
            if curr == v:
                return 1
            if memo[curr] != -1:
                return memo[curr]
            total = 0
            for nxt in adj[curr]:
                total = (total + dfs(nxt)) % mod
            memo[curr] = total
            return total

        return dfs(u) % mod
