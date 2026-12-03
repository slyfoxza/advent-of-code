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
def python_y2026_d03():
    finput = ''
    width = 0
    height = 0

    with open("y2026/d03/input") as f:
        while len(line := f.readline().rstrip()) != 0:
            finput += line
            if width == 0:
                width = len(line)
            height += 1

    n_squares = 0
    for length in range(1, width):
        for x in range(0, width - length):
            for y in range(0, height - length):
                if finput[y * width + x] != '#':
                    continue

                if finput[y * width + x + length] == '#' and \
                        finput[(y + length) * width + x] == '#' and \
                        finput[(y + length) * width + x + length] == '#':
                    n_squares += 1

    return (n_squares, 0)

if __name__ == '__main__':
    print(*python_y2026_d03())
