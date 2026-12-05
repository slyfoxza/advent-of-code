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
from functools import Placeholder, partial
import itertools
import operator
import re

def append(value, state):
    if state == 0 or state >= 1000:
        return value
    else:
        return state * 10 + value

def octal(state):
    newstate = int(oct(state)[2:])
    return state if newstate >= 10_000 else newstate

def backspace(state):
    state = str(state)
    return 0 if len(state) == 1 else int(state[:-1])

def change(old, new, state):
    return int(str(state).replace(old, new))

def safemul(value, state):
    newstate = state * value
    return state if newstate >= 10_000 else newstate

RE_APPEND = re.compile(r"\[(\d+)\]")
RE_MUL = re.compile(r"\[\*(\d+)\]")
RE_DIV = re.compile(r"\[/(\d+)\]")
RE_CHANGE = re.compile(r"\[(\d+)->(\d+)\]")

def python_y2026_d05():
    keypad = []
    with open("y2026/d05/input") as f:
        for button in f.read().rstrip().split():
            if button == '[oct]':
                keypad.append(octal)
            elif button == '[bksp]':
                keypad.append(backspace)
            elif m := RE_APPEND.fullmatch(button):
                keypad.append(partial(append, int(m[1])))
            elif m := RE_MUL.fullmatch(button):
                keypad.append(partial(safemul, int(m[1])))
            elif m := RE_DIV.fullmatch(button):
                keypad.append(partial(operator.floordiv, Placeholder, int(m[1])))
            elif m := RE_CHANGE.fullmatch(button):
                keypad.append(partial(change, m[1], m[2]))

    sum_max3 = 0
    seen = set()
    queue = [(backspace, 0, 0)]
    while len(queue) != 0:
        button, value, depth = queue.pop(0)
        value = button(value)
        if value in seen:
            continue
        seen.add(value)

        if depth <= 3:
            sum_max3 += value

        for button in keypad:
            queue.append((button, value, depth + 1))

    sum_all = 0
    for value in seen:
        sum_all += value
    return (sum_max3, sum_all)

if __name__ == '__main__':
    print(*python_y2026_d05())
