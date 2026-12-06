#!/usr/bin/env python3
"""简易 grep：在文件里查找包含关键字的行，输出行号和内容。

用法:
    python3 grep_lite.py <关键字> <文件路径> [-i 忽略大小写]
"""
import sys


def main():
    args = [a for a in sys.argv[1:] if a != "-i"]
    ignore_case = "-i" in sys.argv[1:]
    if len(args) != 2:
        print(f"用法: {sys.argv[0]} <关键字> <文件路径> [-i]")
        sys.exit(1)
    keyword, path = args
    if ignore_case:
        keyword = keyword.lower()
    with open(path, encoding="utf-8", errors="ignore") as f:
        for i, line in enumerate(f, start=1):
            hay = line.lower() if ignore_case else line
            if keyword in hay:
                print(f"{i}: {line}", end="")


if __name__ == "__main__":
    main()
