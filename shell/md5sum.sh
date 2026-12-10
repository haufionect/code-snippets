#!/bin/bash
# 计算文件的 MD5 值（用系统 md5sum 命令）。
#
# 用法: bash md5sum.sh <文件路径> [文件路径 ...]
if [ $# -eq 0 ]; then
  echo "用法: $0 <文件路径> [文件路径 ...]"
  exit 1
fi
for f in "$@"; do
  if [ -f "$f" ]; then
    md5sum "$f"
  else
    echo "文件不存在: $f" >&2
  fi
done
