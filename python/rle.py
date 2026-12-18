#!/usr/bin/env python3
"""游程编码（RLE）：连续重复字符压缩成 字符+次数。

用法:
    python3 rle.py encode aaabbc
    # a3b2c1
    python3 rle.py decode a3b2c1
    # aaabbc
"""
import re
import sys


def encode(text):
    if not text:
        return ""
    parts = []
    run_char, run_len = text[0], 1
    for ch in text[1:]:
        if ch == run_char:
            run_len += 1
        else:
            parts.append(f"{run_char}{run_len}")
            run_char, run_len = ch, 1
    parts.append(f"{run_char}{run_len}")
    return "".join(parts)


def decode(text):
    return "".join(ch * int(n) for ch, n in re.findall(r"(.)(\d+)", text))


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("encode", "decode"):
        print("用法: rle.py encode|decode <文本>")
        sys.exit(1)
    fn = encode if sys.argv[1] == "encode" else decode
    print(fn(sys.argv[2]))
