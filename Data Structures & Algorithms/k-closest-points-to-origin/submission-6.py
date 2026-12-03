class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        hep = []

        for x, y in points:
            d = x * x + y * y

            heapq.heappush_max(hep, [d, x, y])

            if len(hep) > k:
                heapq.heappop_max(hep)

        res = []

        for _, x, y in hep:
            res.append([x, y])

        return res