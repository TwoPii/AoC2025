#!/usr/bin/env python3
import sys
import math

def parse_blocks(lines):
    # Keep trailing spaces (strip only newline)
    rows = [ln.rstrip('\n') for ln in lines]
    width = max(len(r) for r in rows)
    rows = [r.ljust(width) for r in rows]   # pad to same width
    R = len(rows)

    # Build columns as strings (top->bottom)
    cols = [''.join(rows[r][c] for r in range(R)) for c in range(width)]

    # Find contiguous non-empty-column blocks (separated by full-space columns)
    blocks = []
    c = 0
    while c < width:
        if cols[c].strip() == '':
            c += 1
            continue
        start = c
        while c < width and cols[c].strip() != '':
            c += 1
        blocks.append(list(range(start, c)))
    return rows, blocks

def solve_part(rows, blocks, right_to_left_columns=False):
    results = []
    R = len(rows)
    for block in blocks:
        # find the operator in the bottom row inside this block (first non-space in bottom row)
        op = None
        for col in block:
            ch = rows[-1][col]
            if ch.strip() != '':
                op = ch
                break
        if op is None:
            raise ValueError("No operator found in block columns: {}".format(block))

        # collect number columns: columns that have at least one digit/char above the bottom row
        num_cols = []
        for col in block:
            # collect non-space chars from rows[0..R-2] (top to one above bottom)
            digits = ''.join(rows[r][col] for r in range(R-1) if rows[r][col] != ' ')
            if digits != '':
                num_cols.append((col, digits))

        # choose order of columns: left-to-right for part1, right-to-left for part2
        if right_to_left_columns:
            nums = [int(d) for (_c, d) in reversed(num_cols)]
        else:
            nums = [int(d) for (_c, d) in num_cols]

        if op == '*':
            results.append(math.prod(nums))
        elif op == '+':
            results.append(sum(nums))
        else:
            raise ValueError("Unknown operator '{}' in block {}".format(op, block))

    return results

def main(path):
    with open(path, 'r') as f:
        lines = f.readlines()

    rows, blocks = parse_blocks(lines)

    part1_results = solve_part(rows, blocks, right_to_left_columns=False)
    part2_results = solve_part(rows, blocks, right_to_left_columns=True)

    print("Part 1 per-problem results:", part1_results)
    print("Part 1 grand total:", sum(part1_results))
    print()
    print("Part 2 per-problem results:", part2_results)
    print("Part 2 grand total:", sum(part2_results))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 trash_compactor.py <input-file>")
        sys.exit(1)
    main(sys.argv[1])
