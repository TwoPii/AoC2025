import sys

file = sys.argv[1]

def count_upper_rolls(wall, l, r):
    count = 0
    if l > 0:
        if r > 0 and wall[l-1][r-1] == '@':
            count += 1
        if r < len(wall[l]) - 1 and wall[l-1][r+1] == '@':
            count += 1
        if wall[l-1][r] == '@':
            count += 1
    return count

def count_line_rolls(wall, l, r):
    count = 0
    if r > 0 and wall[l][r-1] == '@':
        count += 1
    if r < len(wall[l]) - 1 and wall[l][r+1] == '@':
        count += 1
    return count

def count_lower_rolls(wall, l, r):
    count = 0
    if l < len(wall) - 1:
        if r > 0 and wall[l+1][r-1] == '@':
            count += 1
        if r < len(wall[l]) - 1 and wall[l+1][r+1] == '@':
            count += 1
        if wall[l+1][r] == '@':
            count += 1
    return count

def is_accessible(wall, l, r):
    if wall[l][r] != '@':
        return False
    
    rolls = 0
    rolls += count_upper_rolls(wall, l, r)
    rolls += count_line_rolls(wall, l, r)
    rolls += count_lower_rolls(wall, l, r)

    return rolls < 4


with open(file) as f:
    wall = [list(line.strip()) for line in f]

# ---- Part 1 ----
accessible_initial = sum(
    is_accessible(wall, l, r)
    for l in range(len(wall))
    for r in range(len(wall[l]))
)
print("Accessible rolls:", accessible_initial)

# ---- Part 2 ----
total_removed = 0

while True:
    to_remove = []

    for l in range(len(wall)):
        for r in range(len(wall[l])):
            if is_accessible(wall, l, r):
                to_remove.append((l, r))

    if not to_remove:
        break

    # remove them
    for l, r in to_remove:
        wall[l][r] = '.'

    total_removed += len(to_remove)

print("Total removable rolls:", total_removed)
