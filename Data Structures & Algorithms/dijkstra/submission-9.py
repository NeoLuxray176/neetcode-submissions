class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        adj = [[] for _ in range(n)]
        
        for u, v, w in edges:
            adj[u].append([v, w])
        
        dists = [float("inf")] * n
        dists[src] = 0
        pq = [[src, 0]]

        while pq:
            u, w1 = heapq.heappop(pq)

            if dists[u] < w1:
                continue

            for v, w2 in adj[u]:
                if w1 + w2 < dists[v]:
                    dists[v] = w1 + w2
                    heapq.heappush(pq, [v, w1 + w2])

        res = {}
        for i in range(n):
            if dists[i] == float("inf"):
                res[i] = -1
            else:
                res[i] = dists[i]

        return res