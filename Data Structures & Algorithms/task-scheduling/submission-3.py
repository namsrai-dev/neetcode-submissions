class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        my_dict = Counter(tasks)
        max_heap = [-cnt for cnt in my_dict.values()]
        heapq.heapify(max_heap)
        queue = deque([])
        res = 0
        while queue or max_heap:    

            if queue:
                for i in range(len(queue)):
                    # if queue[i][1] == 0:
                    #     popedq = queue.popleft()
                    #     print(popedq)
                    #     heapq.heappush(max_heap, popedq[0])
                    
                    queue[i][1] -= 1


            if max_heap:
                popped = heapq.heappop(max_heap)
                if popped < -1:
                    queue.append([popped + 1, n])

            if queue and queue[0][1] == 0:
                popedq = queue.popleft()
                heapq.heappush(max_heap, popedq[0])

            res += 1

        return res
