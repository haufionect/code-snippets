#!/usr/bin/env bash
# 把字节数转成人性化单位（KiB/MiB/...）。
# 用法: ./prettybytes.sh 1536   # 1.5 KiB
if [ $# -ne 1 ]; then
  echo "用法: prettybytes.sh <字节数>"
  exit 1
fi
awk -v n="$1" 'BEGIN {
  split("B KiB MiB GiB TiB PiB", units, " ")
  size = n
  for (i = 1; i <= 6; i++) {
    if (size < 1024 || i == 6) {
      if (i == 1) printf "%d B\n", size
      else printf "%.1f %s\n", size, units[i]
      exit
    }
    size /= 1024
  }
}'
