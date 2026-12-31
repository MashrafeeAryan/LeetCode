class Solution:
    def minCost(self, n: int, edges: List[List[int]]) -> int:
        """
        let's make adjancy list
        but 
        sour as the kaye and destination as the (destinaion, time)
        destination: (source, 2*w)


        """

        graph = defaultdict(list)
        for source, destination, cost in edges:
            graph[source].append((destination, cost))
            graph[destination].append((source, 2*cost))

        dist = [float("inf")] * n

        dist[0] = 0
        min_heap = [(0,0)]

        while min_heap:
            time, node = heapq.heappop(min_heap)

            if time > dist[node]:
                continue
            
            for neighbor, weight in graph[node]:
                new_time = time+weight

                if new_time < dist[neighbor]:
                    dist[neighbor]= new_time
                    heapq.heappush(min_heap, (new_time, neighbor))
        if dist[-1] == float("inf"):
            return -1

        return dist[-1]