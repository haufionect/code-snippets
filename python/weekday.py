#!/usr/bin/env python3
"""查星期几：输入日期，输出它是星期几。

用法:
    python3 weekday.py [YYYY-MM-DD，默认今天]
"""
import sys
from datetime import date, datetime

WEEKDAYS = ["星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"]


def main():
    if len(sys.argv) > 1:
        d = datetime.strptime(sys.argv[1], "%Y-%m-%d").date()
    else:
        d = date.today()
    print(f"{d.isoformat()} 是{WEEKDAYS[d.weekday()]}")


if __name__ == "__main__":
    main()
