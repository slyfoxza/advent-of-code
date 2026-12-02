# Copyright 2026 Philip Cronje
#
# This file is part of my Advent of Code solution repository. It is free software: you can
# redistribute it and/or modify it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or (at your option) any later
# version.
#
# This repository is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
# without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License along with this repository. If
# not, see <https://www.gnu.org/licenses/>.
import collections
from functools import reduce
import operator

def python_y2026_d01():
    counter = collections.Counter()
    with open("y2026/d01/input") as f:
        while len(line := f.readline().rstrip()) != 0:
            value = int(line)
            counter[value] += 1

    most_common = counter.most_common()
    most_common_product = reduce(operator.mul, (x[0] for x in most_common[:3]))
    least_common_product = reduce(operator.mul, (x[0] for x in most_common[:-3-1:-1]))
    return (most_common_product, least_common_product)

if __name__ == '__main__':
    print(*python_y2026_d01())
