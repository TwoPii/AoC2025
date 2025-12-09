# Part 1
def move(dir, n, dial, zeros):
  if (dir == 'L'):
    dial = (dial - n) % 100
  else:
    dial = (dial + n) % 100

  if (dial == 0):
    zeros += 1

  return (dial, zeros)

# Part 2
def move_clicks(dir, n, dial, zeros):
  if (dir == 'L'):
    if (dial - n < 0):
      if ((dial - n) % 100 == 0):
        zeros +=((n - dial) // 100) + 1
      else:
        zeros += -((n - dial) // -100)
    dial = (dial - n) % 100
  else:
    if (dial + n >= 100):
      zeros += ((dial + n) // 100)
    dial = (dial + n) % 100

  return (dial, zeros)

with open("./input.txt") as input:
  zeros = 0
  dial  = 50
  for line in input:
    dial, zeros = move_clicks(line[0], int(line[1:]), dial, zeros)
    print(line, dial, zeros)
  print(zeros)