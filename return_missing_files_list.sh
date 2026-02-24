#!/bin/bash

# For a txt list of files, return those that do not exist to stdout

# Input
FILE_LIST="$1"

# The input file is redirected to the while loop
while read -r file; do
    # Check if the file does NOT exist
    [ ! -e "$file" ] && echo "$file"
done < ${FILE_LIST}

