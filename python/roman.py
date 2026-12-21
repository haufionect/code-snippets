#!/usr/bin/env python3
"""把 1-3999 的整数转成罗马数字。

用法:
    python3 roman.py 2026
    # MMXXVI
"""
import sys

TABLE = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]


def to_roman(n):
    parts = []
    for value, symbol in TABLE:
        while n >= value:
            parts.append(symbol)
            n -= value
    return "".join(parts)


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        print("用法: roman.py <1-3999>")
        sys.exit(1)
    num = int(sys.argv[1])
    if not 1 <= num <= 3999:
        print("范围是 1-3999")
        sys.exit(1)
    print(to_roman(num))
