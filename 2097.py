from collections import defaultdict


class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj: dict[int, list[int]] = defaultdict(list)
        degree_diff: dict[int, int] = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            degree_diff[u] += 1
            degree_diff[v] -= 1

        start = pairs[0][0]
        for node, diff in degree_diff.items():
            if diff == 1:
                start = node
                break

        route: list[int] = []

        def dfs(curr: int) -> None:
            while adj[curr]:
                nxt = adj[curr].pop()
                dfs(nxt)
            route.append(curr)

        dfs(start)
        route.reverse()

        return [[route[i], route[i + 1]] for i in range(len(route) - 1)]