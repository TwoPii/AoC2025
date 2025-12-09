import sys

def add_range(list, line):
    start, end = line.split('-')
    new = range(int(start), int(end) + 1)
    list.append(new)
    return list

def merge_intervals(ranges):
    intervals = [(r.start, r.stop) for r in ranges]
    intervals.sort()

    merged = []
    current_start, current_end = intervals[0]

    for start, end in intervals[1:]:
        if start <= current_end:
            current_end = max(current_end, end)
        else:
            merged.append((current_start, current_end))
            current_start, current_end = start, end

    merged.append((current_start, current_end))

    return merged

file = sys.argv[1]
with open(file) as f:
    reading_ranges = True
    ids_ranges = []
    fresh = 0
    for line in f:
        if reading_ranges:
            if line != '\n':
                ids_ranges = add_range(ids_ranges, line)
            else:
                reading_ranges = False
        else:
            id = int(line)
            fresh += 1 if sum([1 if id in range else 0 for range in ids_ranges]) > 0 else 0
    print("Fresh ingredients: ", fresh)

    effective_ranges = merge_intervals(ids_ranges)
    fresh_ids = sum(end - start for start, end in effective_ranges)
    print("Ingredient IDs in ranges: ", fresh_ids)


