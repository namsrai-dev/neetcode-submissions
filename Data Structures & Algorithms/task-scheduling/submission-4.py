
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        my_dict = Counter(tasks)
        max_heap = [-cnt for cnt in my_dict.values()]
        heapq.heapify(max_heap)
        queue = deque()
        res = 0

        while queue or max_heap:
            res += 1

            if max_heap:
                popped = heapq.heappop(max_heap)
                if popped < -1:
                    queue.append([popped + 1, res + n])   # ready time, not a countdown
            else:
                res = queue[0][1]                         # skip all idle cycles at once

            if queue and queue[0][1] == res:
                heapq.heappush(max_heap, queue.popleft()[0])

        return res
