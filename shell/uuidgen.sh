#!/bin/bash
# 生成随机 UUID（版本 4）。
#
# 用法:
#     ./uuidgen.sh        # 生成 1 个
#     ./uuidgen.sh 5      # 生成 5 个

count=${1:-1}
if ! [[ $count =~ ^[0-9]+$ ]] || [ "$count" -lt 1 ]; then
  echo "用法: uuidgen.sh [数量]"
  exit 1
fi

for ((i = 0; i < count; i++)); do
  if [ -r /proc/sys/kernel/random/uuid ]; then
    cat /proc/sys/kernel/random/uuid
  else
    od -An -tx1 -N16 /dev/urandom | tr -d ' \n' | \
      sed -E 's/^(.{8})(.{4})(.{4})(.{4})(.{12})$/\1-\2-4\3-\4-\5/'
    echo
  fi
done
