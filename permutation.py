from itertools import permutations

def solve(puzzle):
    left, right = puzzle.split("=")
    words = left.split("+") + [right]
    letters = list(set("".join(words)))

    for perm in permutations(range(10), len(letters)):
        assign = dict(zip(letters, perm))

        # Leading letter cannot be zero
        if any(assign[w[0]] == 0 for w in words):
            continue
        
        # Convert word to number
        def val(w):
            return int("".join(str(assign[c]) for c in w))

        # Check equation
        if sum(val(w) for w in left.split("+")) == val(right):
            print("Solution:", assign)
            return

    print("No solution found")

# Example
solve("SEND+MORE=MONEY")
if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python3 cryptarithmetic.py 'SEND+MORE=MONEY'")
        sys.exit(1)
    
    puzzle = sys.argv[1]
    solve(puzzle)