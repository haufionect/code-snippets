#!/usr/bin/env python3
"""Base64 编解码。

用法:
    python3 b64encode.py encode <文本>
    python3 b64encode.py decode <Base64 文本>
"""
import base64
import sys


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("encode", "decode"):
        print(f"用法: {sys.argv[0]} encode|decode <文本>")
        sys.exit(1)
    text = sys.argv[2]
    if sys.argv[1] == "encode":
        print(base64.b64encode(text.encode()).decode())
    else:
        try:
            print(base64.b64decode(text.encode()).decode())
        except Exception:
            print("不是有效的 Base64 文本")
            sys.exit(1)


if __name__ == "__main__":
    main()
