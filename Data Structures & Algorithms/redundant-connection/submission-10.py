class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges) + 1

        parents = list(range(n))
        size = [1] * n

        def find(x : int) -> int:
            while x != parents[x]:
                parents[x] = parents[parents[x]]
                x = parents[x]
            return x

        for u, v in edges:
            a, b = find(v), find(u)

            if a == b:
                return [u, v]

            if size[a] < size[b]:
                a, b = b, a

            parents[b] = a
            size[a] += size[b]

        return [-1, -1]