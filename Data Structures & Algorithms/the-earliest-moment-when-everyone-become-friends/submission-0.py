class Solution:
    def earliestAcq(self, logs: List[List[int]], n: int) -> int:
        logs.sort()

        parents = list(range(n))
        size = [1] * n
        components = n

        def find(x : int) -> int:
            while x != parents[x]:
                parents[x] = parents[parents[x]]
                x = parents[x]
            return x

        for time, u, v in logs:
            a, b = find(u), find(v)

            if a == b:
                continue

            components -= 1

            if components == 1:
                return time

            if size[a] < size[b]:
                a, b = b, a

            parents[b] = a
            size[a] += size[b]

        return -1