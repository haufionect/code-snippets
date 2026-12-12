#!/usr/bin/env bash
# 求两个整数的最大公约数（辗转相除法）。
#
# 用法:
#     bash gcd.sh <整数1> <整数2>
set -euo pipefail

if [ "$#" -ne 2 ]; then
  echo "用法: $0 <整数1> <整数2>"
  exit 1
fi
if ! [[ "$1" =~ ^-?[0-9]+$ && "$2" =~ ^-?[0-9]+$ ]]; then
  echo "请输入两个整数"
  exit 1
fi
a=${1#-}
b=${2#-}
while [ "$b" -ne 0 ]; do
  t=$((a % b))
  a=$b
  b=$t
done
echo "$a"
