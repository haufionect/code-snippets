#!/usr/bin/env python3
"""凯撒密码：对字母按指定位数移位加密/解密（只处理英文字母）。

用法:
    python3 caesar.py <文本> <位数> [d 解密，默认加密]
"""
import string
import sys


def shift(text, n, decrypt=False):
    if decrypt:
        n = -n
    out = []
    for ch in text:
        if ch in string.ascii_lowercase:
            base = ord("a")
            out.append(chr((ord(ch) - base + n) % 26 + base))
        elif ch in string.ascii_uppercase:
            base = ord("A")
            out.append(chr((ord(ch) - base + n) % 26 + base))
        else:
            out.append(ch)
    return "".join(out)


def main():
    if len(sys.argv) < 3:
        print(f"用法: {sys.argv[0]} <文本> <位数> [d 解密]")
        sys.exit(1)
    print(shift(sys.argv[1], int(sys.argv[2]), len(sys.argv) > 3 and sys.argv[3] == "d"))


if __name__ == "__main__":
    main()
