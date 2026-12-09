#!/bin/bash
# 判断一个数是不是质数
# 用法: bash prime.sh [n]
n=${1:-17}
if ((n < 2)); then
    echo "$n 不是质数"
    exit 0
fi
i=2
while ((i * i <= n)); do
    if ((n % i == 0)); then
        echo "$n 不是质数"
        exit 0
    fi
    i=$((i + 1))
done
echo "$n 是质数"
