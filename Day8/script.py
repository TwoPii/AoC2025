import sys
def main(path):
    with open(path, 'r') as f:
        lines = f.readlines()

if __name__ == "__main__":
    main(sys.argv[1])