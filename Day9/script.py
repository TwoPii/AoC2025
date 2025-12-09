import sys

def tile_area(tile1, tile2):
    y1, x1 = tile1
    y2, x2 = tile2
    area = (abs(x2-x1) + 1) * (abs(y2-y1) +1)
    return area

def main(path):
    tiles = []
    with open(path, 'r') as f:
        for line in f:
            y, x = line.split(',')
            tiles.append((int(x), int(y)))
    max_area = 0

    for i, tile1 in enumerate(tiles):
        for j, tile2 in enumerate(tiles):
            if (i <= j):
                continue
            if tile_area(tile1, tile2) > max_area:
                max_area = tile_area(tile1, tile2)
    
    print(max_area)



if __name__ == "__main__":
    main(sys.argv[1])
