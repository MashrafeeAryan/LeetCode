class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        """
        if not a soruce node cant send signals:
            return -1
        
        a dict with 
        key: source
        list: (destination, time)

        def recursion(node):

            if node not in dict:
                return
            
            for destination, time in dict[node]:
                def(node)
        """

        #dijsktra alog 

        # We create an graph with adjacent nodes
        graph = defaultdict(list)
        for source, destination, time in times:
            graph[source].append((destination, time))
        
        # stores the corresponding time or min time it takes
        # to reach the node from the starting node
        # index corresponds to the node
        # index 1 means node 1
        # explains why we need n+1
        dist = [float("inf")] * (n+1)
        dist[k] = 0

        #Why do we use  min heap again?
        # min heap tells us which node to process first
        # usually the one that gets the signal first
        #ex: [(1,3), (5,2)] # (arrival_time, node)
        # we process (1, 3) first because signal 
        # reaches it first
        min_heap = [(0, k)]

        while min_heap:
            time, node = heapq.heappop(min_heap)

            # if curr_time > min_time to reach node.
            # We ignnore it
            if time > dist[node]:
                continue

            for neighbor, weight in graph[node]:
                new_time = time + weight

                if new_time < dist[neighbor]:
                    dist[neighbor] = new_time
                    heapq.heappush(min_heap, (new_time, neighbor))
        
        answer = max(dist[1:])

        if answer == float("inf"):
            return -1

        return answer