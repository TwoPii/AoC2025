def get_max_in_range(bank, start, end):
    values = bank[start: end]
    i, p, max = 0, start, 0
    for n in values:
        if n > max:
            max = n
            i = p
        p += 1
    return max, i

def get_max_joltage_twelve(bank): #[1, 3, 3, 8, 7]
    digits = []
    start = 0
    for k in range(0,12):
        max, i = get_max_in_range(bank, start, len(bank) - (11 - k))
        start = i + 1
        digits.append(max)
    joltage = ''
    for digit in digits:
        joltage += str(digit)
    return int(joltage)

def get_max_joltage_two(bank): #[1, 3, 3, 8, 7]
    print('Bank: ', bank)
    first, first_index = get_max_in_range(bank, 0, len(bank) - 1)
    print('Max and index: ', first, first_index)
    second, _ = get_max_in_range(bank, first_index + 1, len(bank))
    print('Second max and joltage: ', second, str(first)+str(second))
    return int(str(first) + str(second))

with open('./input.txt') as f:
    total = 0
    for bank in f:
        bank = bank.replace('\n', '')
        print('Bank: ', bank)
        bank_joltage = get_max_joltage_twelve(list([int(c) for c in bank]))
        print(bank_joltage)
        total += bank_joltage
    print('Max voltage: ', total)