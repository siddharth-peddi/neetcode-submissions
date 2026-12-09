from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks, n):
        count = Counter(tasks) # gives the count of tasks
        max_heap = [-c for c in count.values()] # -ve of tasks' values
        heapq.heapify(max_heap) # max heap

        queue = deque() # holds tasks during cooldown 
        time = 0 # counts intervals including time

        while max_heap or queue: # if we have tasks in either
            time += 1 # keep moving time

            if max_heap: # if there's elements
                remaining = heapq.heappop(max_heap) + 1 # 

                if remaining != 0:
                    queue.append((remaining, time + n))
            
            if queue and queue[0][1] == time:
                heapq.heappush(max_heap, queue.popleft()[0])
        
        return time