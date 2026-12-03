class Solution:
    def graphColoring(self, adj, m):
        v = len(adj)
        colors = [0] * v

        def is_safe(node, c):
            for neighbor in adj[node]:
                if colors[neighbor] == c:
                    return False
            return True

        def solve(node):
            if node == v:
                return True
            for c in range(1, m + 1):
                if is_safe(node, c):
                    colors[node] = c
                    if solve(node + 1):
                        return True
                    colors[node] = 0
            return False

        return solve(0)
