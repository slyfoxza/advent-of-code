/* Copyright 2026 Philip Cronje
 *
 * This file is part of my Advent of Code solution repository. It is free software: you can
 * redistribute it and/or modify it under the terms of the GNU General Public License as published
 * by the Free Software Foundation, either version 3 of the License, or (at your option) any later
 * version.
 *
 * This repository is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY;
 * without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License along with this repository. If
 * not, see <https://www.gnu.org/licenses/>. */
import std.stdio : stderr;
import std.string : fromStringz;

extern (C++, PyInit) {
	nothrow bool initialize();
	nothrow const(char*) errorMessage();
	nothrow void finalize();
}

unittest {
	if (!PyInit.initialize()) {
		stderr.writefln("Python initialization failed: %s", PyInit.errorMessage().fromStringz());
		assert(0);
	}
	PyInit.finalize();
}

void main() {
}
