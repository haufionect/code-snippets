#!/bin/bash
# 把标题转成 URL 友好的 slug。
#
# 用法:
#     ./slugify.sh Hello, World! 2026
#     # hello-world-2026

if [ $# -eq 0 ]; then
  echo "用法: slugify.sh <文本...>"
  exit 1
fi

printf '%s' "$*" \
  | tr '[:upper:]' '[:lower:]' \
  | sed -E 's/[^a-z0-9]+/-/g; s/^-+//; s/-+$//'
echo
