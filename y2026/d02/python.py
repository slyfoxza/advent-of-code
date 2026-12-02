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
def python_y2026_d02():
    waypoints = 'roygbv'

    with open("y2026/d02/input") as f:
        finput = f.read().rstrip()

    distance = 0
    i = 0
    for c in finput:
        if c == waypoints[i]:
            distance += len(waypoints)
        else:
            j = waypoints.index(c)
            distance += (j - i) % len(waypoints)
            i = j

    sfinput = sorted(finput, key=lambda c: -((waypoints.index(c) - 1) % len(waypoints)))
    max_distance = 0
    i = 0
    for c in sfinput:
        if c == waypoints[i]:
            max_distance += len(waypoints)
        else:
            j = waypoints.index(c)
            max_distance += (j - i) % len(waypoints)
            i = j

    return (distance, max_distance)

if __name__ == '__main__':
    print(*python_y2026_d02())
