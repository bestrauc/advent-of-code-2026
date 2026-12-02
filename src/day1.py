from collections import Counter
import math

import utils

puzzle_input = utils.read_example_input(
    """57
       57
       55
       57
       76
       78
       57
       45
       43
       78
       43
       76
       43
       78
       57
       45
       57
       76
       43
       43
       76"""
)

puzzle_input = utils.read_puzzle_input("inputs/day1.txt")

puzzle_input = [int(n) for n in puzzle_input]


c = Counter(puzzle_input)

top3 = c.most_common()[:3]
ans1 = math.prod(n for (n, _) in top3)
print(ans1)

bottom3 = c.most_common()[-3:]
ans2 = math.prod(n for (n, _) in bottom3)
print(ans2)
