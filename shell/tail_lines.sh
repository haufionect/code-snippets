#!/bin/bash
# 输出文件末尾 N 行（tail 的简单封装，带行号提示）。
#
# 用法: bash tail_lines.sh <文件路径> [行数，默认 10]
if [ $# -lt 1 ]; then
  echo "用法: $0 <文件路径> [行数]"
  exit 1
fi
if [ ! -f "$1" ]; then
  echo "文件不存在: $1"
  exit 1
fi
n="${2:-10}"
tail -n "$n" "$1"
