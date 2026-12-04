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
    n_rot_squares = 0
    for y1 in range(0, height):
        for x1 in range(0, width):
            i1 = y1 * width + x1
            if finput[i1] != '#':
                continue

            for y2 in range(y1, height):
                for x2 in range(x1, width):
                    i2 = y2 * width + x2
                    if finput[i2] != '#':
                        continue

                    dx, dy = x2 - x1, y2 - y1
                    if dx == 0:
                        continue
                    dx2, dy2 = -dy, dx

                    x3, y3 = x1 + dx2, y1 + dy2
                    x4, y4 = x2 + dx2, y2 + dy2

                    if x3 < 0 or x3 >= width or y3 < 0 or y3 >= height:
                        continue
                    if x4 < 0 or x4 >= width or y4 < 0 or y4 >= height:
                        continue
                    i3 = y3 * width + x3
                    i4 = y4 * width + x4
                    if finput[i3] == '#' and finput[i4] == '#':
                        n_rot_squares += 1
                        if dy == 0:
                            n_squares += 1

    return (n_squares, n_rot_squares)

if __name__ == '__main__':
    print(*python_y2026_d03())
