import itertools

def solve_cryptarithmetic(word1, word2, result):
    letters = sorted(set(word1 + word2 + result))
    if len(letters) > 10: return "Too many letters"

    for digits in itertools.permutations(range(10), len(letters)):
        map_l_d = dict(zip(letters, digits))
        # No leading zeros
        if map_l_d[word1[0]] == 0 or map_l_d[word2[0]] == 0 or map_l_d[result[0]] == 0:
            continue
        
        n1 = int("".join(str(map_l_d[c]) for c in word1))
        n2 = int("".join(str(map_l_d[c]) for c in word2))
        res = int("".join(str(map_l_d[c]) for c in result))
        
        if n1 + n2 == res:
            return f"Solution: {map_l_d}, {n1}+{n2}={res}"
    return "No solution"

print(solve_cryptarithmetic('SEND', 'MORE', 'MONEY'))