import heapq

class BinaryHeap:
    def __init__(self):
        self.heap = []
        self.entry_finder = {}

    def push(self, key, priority):
        if key in self.entry_finder:
            self.remove(key)
        entry = [priority, key]
        self.entry_finder[key] = entry
        heapq.heappush(self.heap, entry)

    def remove(self, key):
        entry = self.entry_finder.pop(key)
        entry[1] = '<removed>'

    def pop(self):
        while self.heap:
            priority, key = heapq.heappop(self.heap)
            if key != '<removed>':
                del self.entry_finder[key]
                return key, priority
        raise KeyError('pop from an empty priority queue')

    def empty(self):
        return not any(k != '<removed>' for _, k in self.heap)


def dijkstra(graph, start):
    # graph: dict[node] = list of (neighbor, weight)
    dist = {start: 0}
    prev = {}
    pq = BinaryHeap()
    pq.push(start, 0)
    while True:
        try:
            u, d = pq.pop()
        except KeyError:
            break
        if d != dist.get(u, float('inf')):
            continue
        for v, w in graph.get(u, []):
            nd = d + w
            if nd < dist.get(v, float('inf')):
                dist[v] = nd
                prev[v] = u
                pq.push(v, nd)
    return dist, prev


if __name__ == '__main__':
    g = {
        'A': [('B', 1), ('C', 4)],
        'B': [('C', 2), ('D', 5)],
        'C': [('D', 1)],
        'D': []
    }
    dist, prev = dijkstra(g, 'A')
    print('distances:', dist)
    print('prev:', prev)
