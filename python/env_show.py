#!/usr/bin/env python3
"""查看环境变量：打印指定变量的值，或按前缀列出所有匹配变量。

用法:
    python3 env_show.py [变量名或前缀，不给则列出全部]
"""
import os
import sys


def main():
    if len(sys.argv) > 1:
        key = sys.argv[1]
        if key in os.environ:
            print(f"{key}={os.environ[key]}")
        else:
            found = {k: v for k, v in os.environ.items() if k.startswith(key)}
            if not found:
                print(f"没有找到变量: {key}")
            for k in sorted(found):
                print(f"{k}={found[k]}")
    else:
        for k in sorted(os.environ):
            print(f"{k}={os.environ[k]}")


if __name__ == "__main__":
    main()
