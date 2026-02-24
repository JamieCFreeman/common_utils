#!/usr/bin/env python3

# importing os.path module
import os
import sys
from pathlib import Path

from list_operations import filt_list
from list_operations import flatten_list
from list_operations import newline_join_list

def check_extension(filename, expected_ext=".fas1k"):
	file_path = Path(filename)
	return file_path.suffix.lower() == expected_ext.lower()

def list_full_paths(dir):
	# Pathlib used object-oriented approach
	p = Path(dir)
	return [str(item.resolve()) for item in p.iterdir()]

dir_list = sys.argv[1:]

all_files = flatten_list([list_full_paths(x) for x in dir_list])
files_out = filt_list(all_files, check_extension)
files_out.sort()

print(newline_join_list(files_out))
