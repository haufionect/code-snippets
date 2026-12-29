#!/usr/bin/env bash
# Base64 编解码。
#
# 用法:
#     bash b64encode.sh encode <文本>
#     bash b64encode.sh decode <Base64 文本>
set -euo pipefail

if [ "$#" -ne 2 ] || { [ "$1" != "encode" ] && [ "$1" != "decode" ]; }; then
  echo "用法: $0 encode|decode <文本>"
  exit 1
fi
if [ "$1" = "encode" ]; then
  printf '%s' "$2" | base64 -w 0
  echo
else
  printf '%s' "$2" | base64 -d
  echo
fi
