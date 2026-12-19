from collections import Counter, defaultdict
from itertools import combinations, product


def split(word, positions):
    positions = set(positions)
    return tuple(''.join(letter for index, letter in enumerate(word)
                         if (index in positions) == selected)
                 for selected in (True, False))


def is_dihedral(word):
    half = len(word) // 2
    if not half:
        return True
    for positions in combinations(range(1, len(word)), half - 1):
        first, second = split(word, (0, *positions))
        if any(all(first[index] == second[(shift + orientation * index) % half]
                   for index in range(half))
               for shift in range(half) for orientation in (1, -1)):
            return True
    return False


def representative(subword):
    pivot = subword.index('2')
    tail = subword[pivot + 1:] + subword[:pivot]
    return min(tail, tail[::-1])


def main():
    for block_length in range(1, 4):
        block = '2' * block_length
        abelian_left, abelian_right = '0011' + block, '01' + block + '10'
        assert Counter(abelian_left) == Counter(abelian_right)
        assert not is_dihedral('000110' + block + block)
        assert not is_dihedral(abelian_left + abelian_right)
    print('First three members of each family: no dihedral split')
    word = '0011201210'
    zeros = [index for index, letter in enumerate(word) if letter == '0']
    ones = [index for index, letter in enumerate(word) if letter == '1']
    pivot = word.index('2')
    pairs = Counter(tuple(sorted(map(representative, split(word, (pivot, *first, *second)))))
                    for first in combinations(zeros, 2) for second in combinations(ones, 2))
    assert pairs == {('0011', '0101'): 6, ('0011', '0110'): 6,
                     ('0011', '1001'): 6, ('0101', '1001'): 18}
    groups = defaultdict(list)
    for letters in product('012', repeat=4):
        groups[tuple(sorted(letters))].append(''.join(letters))
    count = 0
    for words in groups.values():
        for first, second in product(words, repeat=2):
            assert is_dihedral(first + second), (first, second)
            count += 1
    assert count == 639
    for pair, multiplicity in sorted(pairs.items()):
        print(f'{pair[0]}  {pair[1]}  {multiplicity}')
    print(f'Length-eight ternary abelian squares: {count} of {count} admit dihedral splits')


if __name__ == '__main__':
    main()
