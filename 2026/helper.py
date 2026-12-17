#!/usr/bin/python
"""Advent of Code Helper File"""

from sys import argv
from pathlib import Path

#===============================================================================
def arg_check(argc=2):
    """Checks for valid number of args"""
    global VERBOSITY_LEVEL
    if len(argv) == argc + 1:
        try:
            VERBOSITY_LEVEL = int(argv[-1])
            argv.pop()
        except:
            pass
    if len(argv) != argc:
        print("Invalid # of arguments")
        exit(1)

#===============================================================================
def resolve(filename):
    shortcut = Path(f"input/{filename}")
    if shortcut.exists() and shortcut.is_file():
        return shortcut
    return filename

#===============================================================================
def read_line(filename):
    """Extract lines from file"""
    with open(resolve(filename),encoding="utf8") as file:
        return file.read()[:-1]

#===============================================================================
def read_lines(filename):
    """Extract lines from file"""
    content = []
    with open(resolve(filename),encoding="utf8") as file:
        lines = file.read().split('\n')
    for line in lines:
        if line:
            content.append(line)
    return content

#===============================================================================
def read_sections(filename):
    """Extract lines from file"""
    content = []
    section = []
    with open(resolve(filename),encoding="utf8") as file:
        lines = file.read().split('\n')
    for line in lines:
        if line:
            section.append(line)
        else:
            content.append(section)
            section = []
    if section:
        content.append(section)
    return content

#===============================================================================
def read_arg(i=1):
    return argv[i]

#===============================================================================
def read_args(i=1):
    return argv[i:]

#===============================================================================
VERBOSITY_LEVEL = 0
def debug_print(*args, verbosity=1, **kwargs):
    if verbosity <= VERBOSITY_LEVEL:
        print(*args, **kwargs)

#===============================================================================
def plot(
    points: list[tuple[int,int]],
    filename: str,
    scale: int = 1,
    padding: Optional[int] = None,
    point_size: Optional[int] = None
):
    from math import log10
    from PIL import Image, ImageDraw
    if scale < 1:
        raise ValueError("scale must be greater than or equal to 1")
    xp = [x for x, _ in points]
    yp = [y for _, y in points]
    min_x, max_x = min(xp), max(xp)
    min_y, max_y = min(yp), max(yp)
    min_dim = min(max_x - min_x, max_y - min_y) + 1
    if padding is None:
        padding = max(min_dim, 20) // 10
    if point_size is None:
        point_size = int(log10(min_dim)) + 1
    if point_size < 1:
        raise ValueError("point_size must be greater than or equal to 1")
    width  = (max_x - min_x + 1) + 2 * padding
    height = (max_y - min_y + 1) + 2 * padding
    mode = "1" # Monochrome
    img = Image.new(mode, (width, height), 1)
    pixels = img.load()
    r = point_size / 2
    if point_size == 1:
        def set(x,y): pixels[x,y] = 0
        _plot = lambda x,y: set(x,y)
    else:
        draw = ImageDraw.Draw(img)
        _plot = lambda x,y: draw.ellipse([x-r, y-r, x+r, y+r], fill=0)
    for px, py in points:
        x = px - min_x + padding
        y = py - min_y + padding
        _plot(x,y)
    if scale > 1:
        img = img.resize(
            (width * scale, height * scale),
            resample=Image.Resampling.NEAREST
        )
    img.save(filename)
    img.show()

