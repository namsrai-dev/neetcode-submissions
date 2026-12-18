class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        my_list = []
        ret = 0

        for num in nums:
            heapq.heappush(my_list, -num)

        for i in range(k):
            ret = heapq.heappop(my_list) * -1

        return ret