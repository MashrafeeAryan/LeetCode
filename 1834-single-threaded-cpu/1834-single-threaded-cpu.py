import heapq

class Solution:
    def getOrder(self, tasks: list[list[int]]) -> list[int]:

        tasks = [(enqueueTime, processingTime, idx)
                 for idx, (enqueueTime, processingTime) in enumerate(tasks)]
        tasks.sort()

        results = []
        i = 0
        min_heap = []
        current_time = tasks[0][0]

        while i < len(tasks) or min_heap:

            while i < len(tasks) and tasks[i][0] <= current_time:
                enqueue_time, processing_time, idx = tasks[i]
                heapq.heappush(min_heap, (processing_time, idx))
                i += 1

            if not min_heap:
                current_time = tasks[i][0]
                continue

            curr_processing_time, curr_idx = heapq.heappop(min_heap)
            results.append(curr_idx)
            current_time += curr_processing_time

        return results