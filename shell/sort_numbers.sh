#!/bin/bash
# 把命令行给的数字从小到大排序
# 用法: bash sort_numbers.sh 5 2 8 1
if [ $# -eq 0 ]; then
    set -- 5 2 8 1
fi
for n in "$@"; do
    echo "$n"
done | sort -n
