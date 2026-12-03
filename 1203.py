from collections import defaultdict, deque


class Solution:

    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        item_adj = defaultdict(list)
        item_indegree = [0] * n

        group_adj = defaultdict(list)
        group_indegree = [0] * total_groups

        for v in range(n):
            gv = group[v]
            for u in beforeItems[v]:
                item_adj[u].append(v)
                item_indegree[v] += 1

                gu = group[u]
                if gu != gv:
                    group_adj[gu].append(gv)
                    group_indegree[gv] += 1

        def topo_sort(
            num_nodes: int, adj: dict[int, list[int]], indegree: list[int]
        ) -> list[int]:
            queue = deque(node for node in range(num_nodes) if indegree[node] == 0)
            order = []
            while queue:
                curr = queue.popleft()
                order.append(curr)
                for nxt in adj[curr]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == num_nodes else []

        group_order = topo_sort(total_groups, group_adj, group_indegree)
        if not group_order:
            return []

        item_order = topo_sort(n, item_adj, item_indegree)
        if not item_order:
            return []

        grouped_items: dict[int, list[int]] = defaultdict(list)
        for item in item_order:
            grouped_items[group[item]].append(item)

        result: list[int] = []
        for g in group_order:
            result.extend(grouped_items[g])

        return result