#!/usr/bin/env bash
# 判断某年是不是闰年。
#
# 用法:
#     bash leap_year.sh <年份>
set -euo pipefail

if [ "$#" -ne 1 ]; then
  echo "用法: $0 <年份>"
  exit 1
fi
if ! [[ "$1" =~ ^-?[0-9]+$ ]]; then
  echo "请输入一个年份"
  exit 1
fi
y=$1
if { [ $((y % 4)) -eq 0 ] && [ $((y % 100)) -ne 0 ]; } || [ $((y % 400)) -eq 0 ]; then
  echo "$y 是闰年"
else
  echo "$y 不是闰年"
fi
