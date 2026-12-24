#!/usr/bin/env python3
"""计算文件的 MD5 值（流式读取，大文件也不怕）。

用法:
    python3 md5sum.py <文件路径> [文件路径 ...]
"""
import hashlib
import sys


def md5_of(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if len(sys.argv) < 2:
        print(f"用法: {sys.argv[0]} <文件路径> [文件路径 ...]")
        sys.exit(1)
    for path in sys.argv[1:]:
        try:
            print(f"{md5_of(path)}  {path}")
        except OSError as e:
            print(f"读取失败 {path}: {e}", file=sys.stderr)


if __name__ == "__main__":
    main()
