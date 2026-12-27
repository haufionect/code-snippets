#!/usr/bin/env python3
"""输出文件末尾 N 行（简易 tail）。

用法:
    python3 tail_lines.py <文件路径> [行数，默认 10]
"""
import sys
from collections import deque


def main():
    if len(sys.argv) < 2:
        print(f"用法: {sys.argv[0]} <文件路径> [行数]")
        sys.exit(1)
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    with open(sys.argv[1], encoding="utf-8") as f:
        last = deque(f, maxlen=n)
    for line in last:
        print(line, end="")


if __name__ == "__main__":
    main()
