#!/usr/bin/env python3
"""判断一个数是不是质数。

用法:
    python3 prime.py <n>
"""
import sys


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 17
    print(n, "是质数" if is_prime(n) else "不是质数")
