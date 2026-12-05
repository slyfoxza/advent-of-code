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
import itertools
import re

RE_ALL_WILD = re.compile(r"\?+")

def eval_line(line):
    re_line = re.compile(line.replace("?", "."))
    for n in range(1, len(line) + 1):
        bail = False
        instruction = ['?'] * n
        for seg in itertools.batched(line, n):
            for i in range(len(seg)):
                if instruction[i] != '?' and seg[i] != '?' and instruction[i] != seg[i]:
                    bail = True
                    break
                elif instruction[i] == '?':
                    instruction[i] = seg[i];
            if bail:
                break
        if bail:
            continue

        expansion = (''.join(instruction) * (len(line) // len(instruction) + 1))[:len(line)]
        if re_line.fullmatch(expansion):
            return len(instruction)
    raise "No match"

def python_y2026_d04():
    biggun = ''

    n_instructions = 0
    with open("y2026/d04/input") as f:
        while len(line := f.readline().rstrip()) != 0:
            biggun += line

            if RE_ALL_WILD.fullmatch(line):
                n_instructions += 1
                continue

            vocab = set(line.replace("?", ""))
            if len(vocab) == 1:
                n_instructions += 1
                continue

            n_instructions += eval_line(line)

    return (n_instructions, eval_line(biggun))

if __name__ == '__main__':
    print(*python_y2026_d04())
