#!/bin/bash
# 打印前 n 个斐波那契数
# 用法: bash fibonacci.sh [n]
n=${1:-10}
a=0
b=1
for ((i = 0; i < n; i++)); do
    printf "%s " "$a"
    tmp=$((a + b))
    a=$b
    b=$tmp
done
echo
