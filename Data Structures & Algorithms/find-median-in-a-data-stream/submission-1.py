class MedianFinder:

    def __init__(self):
        self.min_heap = []
        self.max_heap = []
        

    def addNum(self, num: int) -> None:
        if len(self.max_heap) == len(self.min_heap):
            heapq.heappush(self.max_heap, -num)
        else:
            heapq.heappush(self.min_heap, num)

        if self.min_heap and self.max_heap:
            if self.min_heap[0] < -self.max_heap[0]:
                popped_min = heapq.heappop(self.min_heap)
                popped_max = -heapq.heappop(self.max_heap)
                heapq.heappush(self.min_heap, popped_max)
                heapq.heappush(self.max_heap, -popped_min)


    def findMedian(self) -> float:
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        else: 
            return (self.min_heap[0] + -self.max_heap[0]) / 2
