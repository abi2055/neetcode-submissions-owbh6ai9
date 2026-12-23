class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        # start with an adjacency list
        nodes = collections.defaultdict(list)

        for u, v, t in times:
            nodes[u].append((v,t))

        # a visited set because we dont want looping
        # minHeap to track the quickest path, starting with the first node

        minHeap = [(0, k)]
        visited = set()
        min_time = 0

        while minHeap:
            time, node = heapq.heappop(minHeap)
            if node in visited:
                continue
            visited.add(node)
            min_time = max(min_time, time)
            for nei, t in nodes[node]:
                if nei not in visited:
                    heapq.heappush(minHeap, (t + time, nei))
        
        if len(visited) != n:
            return -1 
        return min_time


