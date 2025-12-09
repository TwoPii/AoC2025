def is_invalid(num):
    digits = str(num)
    first = digits[0: len(digits)//2]
    second = digits[len(digits)//2:]
    if first == second:
        return True
    else:
        k = 1
        while k <= len(digits)//2:
            elems = [int(digits[i:i+k]) for i in range(0, len(digits), k)]
            if len(set(elems)) == 1:
                return True
            k += 1
        return False

def find_invalids(range):
    for num in range:
        if (is_invalid(num)):
            yield num

with open('./input.txt') as f:
    invalids = 0
    input = f.readline()
    ranges = input.split(',')
    for r in ranges:
        start, end = [int(n) for n in r.split('-')]
        nums = range(start, end + 1)
        print('Range: ', start, end)
        invalids_in_range = list(find_invalids(nums))
        print('Invalids in range: ', invalids_in_range)
        invalids += sum(invalids_in_range)
        print(invalids)