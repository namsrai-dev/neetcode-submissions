class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.data = []
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        heapq.heappush(self.data, val)
        if len(self.data) > self.k:
            heapq.heappop(self.data)

        return self.data[0]
