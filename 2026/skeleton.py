#!/usr/bin/env python3
"""Advent of Code Solution"""

from helper import *

#===============================================================================
def main():
    """Runs if script is being run as executable"""
    arg_check()
    #content = read_arg()
    #content = read_args()
    #content = read_line(argv[1])
    content = read_lines(argv[1])
    #content = read_sections(argv[1])
    data = process_lines(content)
    result = process_data(data)
    print(result)

#===============================================================================
def process_lines(content):
    """Parse lines into useable data"""
    return content

#===============================================================================
def process_data(data):
    """Process data as needed"""
    return data

#===============================================================================
if __name__ == "__main__":
    main()

