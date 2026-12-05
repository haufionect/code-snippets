#!/bin/bash
# 掷骰子：模拟掷 N 个 M 面骰子，输出每次点数和总和。
#
# 用法: bash dice.sh [个数，默认 2] [面数，默认 6]
n="${1:-2}"
sides="${2:-6}"
sum=0
rolls=""
for ((i = 0; i < n; i++)); do
  r=$((RANDOM % sides + 1))
  sum=$((sum + r))
  rolls="$rolls $r"
done
echo "掷出:$rolls，总和: $sum"
