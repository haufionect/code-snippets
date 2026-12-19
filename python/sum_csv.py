#!/usr/bin/env python3
"""CSV 求和：对 CSV 里指定列的数值求和（跳过表头和非数值）。

用法:
    python3 sum_csv.py <csv 文件> <列名>
"""
import csv
import sys


def main():
    if len(sys.argv) != 3:
        print(f"用法: {sys.argv[0]} <csv 文件> <列名>")
        sys.exit(1)
    total = 0.0
    count = 0
    with open(sys.argv[1], newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                total += float(row[sys.argv[2]])
                count += 1
            except (KeyError, ValueError, TypeError):
                continue
    print(f"列 {sys.argv[2]}：共 {count} 行数值，总和 {total}")


if __name__ == "__main__":
    main()
