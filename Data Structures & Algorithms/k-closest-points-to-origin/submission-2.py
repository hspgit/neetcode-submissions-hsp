class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []

        for x, y in points:
            heapq.heappush(max_heap, (-math.sqrt(x*x + y*y), [x, y]))
            if len(max_heap) > k:
                heapq.heappop(max_heap)
        
        return [el for _, el in max_heap]