class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        min_heap = []
        for stone in stones:
            heapq.heappush(min_heap, -stone)

        while len(min_heap) > 1:
            x = heapq.heappop(min_heap) * -1
            y = heapq.heappop(min_heap) * -1
            if x != y:
                heapq.heappush(min_heap, -abs(x-y))
        
        if not min_heap:
            return 0
        
        return min_heap[0] * -1
