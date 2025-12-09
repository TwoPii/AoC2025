import sys
from typing import List

def part1_count_splits(lines: List[str]) -> int:
    w = len(lines[0])
    beams = [False]*w
    splits = 0
    for row in lines:
        if 'S' in row:
            beams[row.index('S')] = True
            continue
        new_beams = [False]*w
        for i, ch in enumerate(row):
            if ch == '^' and beams[i]:
                splits += 1
                if i-1 >= 0:
                    new_beams[i-1] = True
                if i+1 < w:
                    new_beams[i+1] = True
            elif beams[i]:
                new_beams[i] = True
        beams = new_beams
    return splits

def part2_count_timelines(lines: List[str]) -> int:
    w = len(lines[0])
    counts = [0]*w
    for row in lines:
        if 'S' in row:
            counts[row.index('S')] = 1
            continue
        new_counts = [0]*w
        for i, ch in enumerate(row):
            if ch == '^' and counts[i] > 0:
                if i-1 >= 0:
                    new_counts[i-1] += counts[i]
                if i+1 < w:
                    new_counts[i+1] += counts[i]
            elif counts[i] > 0:
                new_counts[i] += counts[i]
        counts = new_counts
    return sum(counts)


def main(path):
    with open(path, 'r') as f:
        lines = list(l.replace('\n', '') for l in f.readlines())
        print('Part 1 (splits): ', part1_count_splits(lines))
        print('Part 2 (timelines): ', part2_count_timelines(lines))

if __name__ == "__main__":
    main(sys.argv[1])