class Solution:
    def countSCC(self, adj):
        n = len(adj)
        visited = [False] * n
        order = []

        def dfs1(u):
            visited[u] = True
            for v in adj[u]:
                if not visited[v]:
                    dfs1(v)
            order.append(u)

        for i in range(n):
            if not visited[i]:
                dfs1(i)

        rev_adj = [[] for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                rev_adj[v].append(u)

        visited = [False] * n

        def dfs2(u):
            visited[u] = True
            for v in rev_adj[u]:
                if not visited[v]:
                    dfs2(v)

        scc_count = 0
        for u in reversed(order):
            if not visited[u]:
                scc_count += 1
                dfs2(u)

        return scc_count
