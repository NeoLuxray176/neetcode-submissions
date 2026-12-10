class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:
        n = max([max(x, y) for x, y, _ in edges]) + 1

        adj = [[] for _ in range(n)]

        for u, v, d in edges:
            adj[u].append([v, d])

        print(adj)

        dist = [float('inf')] * n
        pq = []

        dist[src] = 0
        heapq.heappush(pq, [0, src])

        while pq:
            d, u = heapq.heappop(pq)

            if d > dist[u]:
                continue

            for k in adj[u]:
                x, weight = k[0], k[1]
                if dist[x] > d + weight:
                    dist[x] = d + weight
                    heapq.heappush(pq, [dist[x], x])

        res = {}
        for i in range(n):
            res[i] = dist[i]
        
        return res
                
