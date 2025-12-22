import sys
from graphlib import TopologicalSorter
import numpy as np

def read_graph(fname):
    with open(fname) as f:
        lines = f.readlines()
    starts, dests = list(zip(*[x.split(":") for x in lines]))
    return dict(zip(starts, [set(x.strip().split(" ")) for x in dests]))

def count_paths(graph, idx, idy):
    ts = TopologicalSorter(graph)
    toposort = list(ts.static_order())[::-1]
    idx, idy = toposort.index(idx), toposort.index(idy)
    counts = np.zeros((len(toposort,)))
    for i in range(len(toposort)-1):
        if i < idx:
            continue
        elif i == idx:
            counts[i] = 1
        for j in graph[toposort[i]]:
            counts[toposort.index(j)] += counts[i]
    return counts[idy]

def main():
    graph = read_graph(sys.argv[1])
    print(f"Part 1: {int(count_paths(graph, "you", "out"))}") 
    p2 = count_paths(graph, "svr", "fft") * count_paths(graph, "fft", "dac") * count_paths(graph, "dac", "out")
    print(f"Part 2: {int(p2)}")
    return

if __name__ == "__main__":
    main()