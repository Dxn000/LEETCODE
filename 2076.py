class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        rank = [0] * n

        def find(i: int) -> int:
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]

        def union(root1: int, root2: int) -> None:
            if rank[root1] < rank[root2]:
                parent[root1] = root2
            elif rank[root1] > rank[root2]:
                parent[root2] = root1
            else:
                parent[root2] = root1
                rank[root1] += 1

        result = []
        for u, v in requests:
            root_u, root_v = find(u), find(v)
            
            if root_u == root_v:
                result.append(True)
                continue
            
            can_connect = True
            for x, y in restrictions:
                root_x, root_y = find(x), find(y)
                if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                    can_connect = False
                    break
            
            if can_connect:
                union(root_u, root_v)
                result.append(True)
            else:
                result.append(False)
                
        return result