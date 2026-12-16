#!/usr/bin/env python3
"""FizzBuzz：3 的倍数打印 Fizz，5 的倍数打印 Buzz，都是打印 FizzBuzz。

用法:
    python3 fizzbuzz.py [n]
"""
import sys


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    for i in range(1, n + 1):
        if i % 15 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)


if __name__ == "__main__":
    main()
