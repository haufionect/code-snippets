#!/usr/bin/env python3
"""Luhn 算法校验银行卡号/IMEI 等号码。

用法:
    python3 luhn.py 79927398713
    # valid
"""
import sys


def luhn_ok(number):
    digits = [int(d) for d in number if d.isdigit()]
    total = 0
    for i, d in enumerate(reversed(digits)):
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("用法: luhn.py <号码>")
        sys.exit(1)
    print("valid" if luhn_ok(sys.argv[1]) else "invalid")
