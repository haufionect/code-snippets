#!/bin/bash
# 查看环境变量：打印指定变量的值，或按前缀列出所有匹配变量。
#
# 用法: bash env_show.sh [变量名或前缀，不给则列出全部]
if [ -n "$1" ]; then
  if [ -n "${!1+x}" ]; then
    echo "$1=${!1}"
  else
    env | grep "^$1" | sort || echo "没有找到变量: $1"
  fi
else
  env | sort
fi
