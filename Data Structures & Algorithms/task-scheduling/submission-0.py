from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks) # gives the count of every task
        max_heap = [-c for c in count.values()] # -ving the counts
        heapq.heapify(max_heap) # gives us the max heap

        queue = deque()
        time = 0

        while max_heap or queue:
            time += 1

            if max_heap:
                remaining = heapq.heappop(max_heap) + 1

                if remaining != 0:
                    queue.append((remaining, time + n))
                
            if queue and queue[0][1] == time:
                heapq.heappush(max_heap, queue.popleft()[0])

        return time
