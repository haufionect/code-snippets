#!/usr/bin/env python3
"""进制转换：把数值从一种进制转到另一种（2-36 进制）。

用法:
    python3 baseconv.py 255 10 16    # ff
    python3 baseconv.py 1010 2 10    # 10
    python3 baseconv.py ff 16 2      # 11111111
"""
import sys

DIGITS = "0123456789abcdefghijklmnopqrstuvwxyz"


def to_base(n, base):
    if n == 0:
        return "0"
    sign = "-" if n < 0 else ""
    n = abs(n)
    out = []
    while n:
        out.append(DIGITS[n % base])
        n //= base
    return sign + "".join(reversed(out))


def main():
    if len(sys.argv) != 4:
        print("用法: baseconv.py <数值> <源进制> <目标进制>")
        sys.exit(1)
    value, src, dst = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if not (2 <= src <= 36 and 2 <= dst <= 36):
        print("进制范围 2-36")
        sys.exit(1)
    print(to_base(int(value, src), dst))


if __name__ == "__main__":
    main()
