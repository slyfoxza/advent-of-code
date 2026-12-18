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
#include <filesystem>
#include <format>
#include <stdexcept>
#include <string>

#include <Python.h>

using namespace std::string_literals;

namespace PyInit {
	static std::string error_;

	bool initialize() noexcept {
		try {
			PyConfig pyConfig;
			PyConfig_InitIsolatedConfig(&pyConfig);
			// To induce failure, uncomment:
			// pyConfig.module_search_paths_set = 1;
			PyStatus status = Py_InitializeFromConfig(&pyConfig);
			if (PyStatus_Exception(status)) {
				if (status.func == nullptr) {
					error_ = status.err_msg;
				} else {
					error_ = std::format("{}: {}", status.func, status.err_msg);
				}
				PyConfig_Clear(&pyConfig);
				return false;
			}
			PyConfig_Clear(&pyConfig);

			const auto sysPath = PySys_GetObject("path");
			const auto path = PyUnicode_FromString(std::filesystem::current_path().c_str());
			PyList_Append(sysPath, path);
			Py_DECREF(path);

			return true;
		} catch (const std::exception& e) {
			error_ = e.what();
			return false;
		} catch (...) {
			error_ = "unspecified error"s;
			return false;
		}
	}

	const char* errorMessage() noexcept {
		return error_.c_str();
	}

	void finalize() noexcept {
		Py_Finalize();
	}
}
