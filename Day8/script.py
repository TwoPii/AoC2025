import sys
import heapq

def dist2(a,b):
    return (
        (a[0] - b[0]) ** 2 +
        (a[1] - b[1]) ** 2 +
        (a[2] - b[2]) ** 2
    )

def main(path):
    points = []
    with open(path, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            x, y, z = map(int, line.split(','))
            points.append((x, y, z))

    part1 = solve_part1(points)
    print("Part 1:", part1)

    part2 = solve_part2(points)
    print("Part 2:", part2)

def dist2(a, b):
    return (
        (a[0] - b[0]) ** 2 +
        (a[1] - b[1]) ** 2 +
        (a[2] - b[2]) ** 2
    )

class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.components = n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.components -= 1
        return True

def solve_part1(points):
    n = len(points)
    k = 1000
    heap = []

    for i in range(n):
        for j in range(i + 1, n):
            d = dist2(points[i], points[j])
            item = (-d, i, j)
            if len(heap) < k:
                heapq.heappush(heap, item)
            else:
                if item > heap[0]:
                    heapq.heapreplace(heap, item)

    # convert to positive distances and sort
    edges = [(-d, i, j) for (d, i, j) in heap]
    edges.sort()

    # run DSU
    dsu = DSU(n)
    for d, i, j in edges:
        dsu.union(i, j)

    # collect component sizes
    comp = {}
    for idx in range(n):
        root = dsu.find(idx)
        comp[root] = dsu.size[root]

    largest = sorted(comp.values(), reverse=True)[:3]
    part1_answer = largest[0] * largest[1] * largest[2]

    return part1_answer

def solve_part2(points):
    n = len(points)
    dsu = DSU(n)

    # create full min-heap of all edges
    heap = []
    for i in range(n):
        for j in range(i + 1, n):
            d = dist2(points[i], points[j])
            heap.append((d, i, j))

    heapq.heapify(heap)

    last_i = last_j = None

    # pop edges in increasing order until fully connected
    while dsu.components > 1:
        d, i, j = heapq.heappop(heap)
        if dsu.union(i, j):
            last_i, last_j = i, j

    # final required pair = last_i, last_j
    xi = points[last_i][0]
    xj = points[last_j][0]
    return xi * xj

if __name__ == "__main__":
    main(sys.argv[1])