#!/usr/bin/env python3
"""求两个整数的最大公约数（辗转相除法）。

用法:
    python3 gcd.py <整数1> <整数2>
"""
import sys


def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def main():
    if len(sys.argv) != 3:
        print(f"用法: {sys.argv[0]} <整数1> <整数2>")
        sys.exit(1)
    try:
        a, b = int(sys.argv[1]), int(sys.argv[2])
    except ValueError:
        print("请输入两个整数")
        sys.exit(1)
    print(gcd(a, b))


if __name__ == "__main__":
    main()
