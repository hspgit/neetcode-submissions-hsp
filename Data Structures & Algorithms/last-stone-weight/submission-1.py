class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        if len(stones) == 1:
            return stones[0]
        
        min_heap = []
        for stone in stones:
            heapq.heappush(min_heap, -stone)
        
        while len(min_heap) > 1:
            heavy_1 = -heapq.heappop(min_heap)
            heavy_2 = -heapq.heappop(min_heap)

            if heavy_1 == heavy_2:
                continue
            else:
                heapq.heappush(min_heap, -abs(heavy_1 - heavy_2))



        return -min_heap[0] if min_heap else 0
