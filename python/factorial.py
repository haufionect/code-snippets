#!/usr/bin/env python3
"""求 n 的阶乘。

用法:
    python3 factorial.py <非负整数>
"""
import sys


def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def main():
    if len(sys.argv) != 2:
        print(f"用法: {sys.argv[0]} <非负整数>")
        sys.exit(1)
    try:
        n = int(sys.argv[1])
    except ValueError:
        print("请输入一个整数")
        sys.exit(1)
    if n < 0:
        print("阶乘只对非负整数定义")
        sys.exit(1)
    print(factorial(n))


if __name__ == "__main__":
    main()
