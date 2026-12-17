class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        my_list = []
        res = []

        for point in points:
            x, y = point[0], point[1]
            heapq.heappush(my_list, [math.sqrt((0-x)*(0-x)+(0-y)*(0-y)), *point])
            # if len(my_list) > k:
            #     heapq.heappop(my_list)

        while k > 0:
            popped = heapq.heappop(my_list)
            res.append([popped[1], popped[2]])
            k-=1

        return res