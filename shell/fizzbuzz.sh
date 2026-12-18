#!/bin/bash
# FizzBuzz：3 的倍数打印 Fizz，5 的倍数打印 Buzz，都是打印 FizzBuzz
# 用法: bash fizzbuzz.sh [n]
n=${1:-20}
for ((i = 1; i <= n; i++)); do
    if ((i % 15 == 0)); then
        echo "FizzBuzz"
    elif ((i % 3 == 0)); then
        echo "Fizz"
    elif ((i % 5 == 0)); then
        echo "Buzz"
    else
        echo "$i"
    fi
done
