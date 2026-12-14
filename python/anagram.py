#!/usr/bin/env python3
"""判断两个单词是不是变位词（字母相同、顺序不同）。

用法:
    python3 anagram.py <单词1> <单词2>
"""
import sys


def is_anagram(a, b):
    return sorted(a.lower()) == sorted(b.lower())


def main():
    if len(sys.argv) != 3:
        print(f"用法: {sys.argv[0]} <单词1> <单词2>")
        sys.exit(1)
    a, b = sys.argv[1], sys.argv[2]
    print("是变位词" if is_anagram(a, b) else "不是变位词")


if __name__ == "__main__":
    main()
