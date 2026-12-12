#!/usr/bin/env bash
#
# count_txt.sh — 统计指定文件夹里有多少个 .txt 文件
#
# 用法:
#   ./count_txt.sh              # 统计当前文件夹（含子文件夹）
#   ./count_txt.sh 某个文件夹    # 统计指定文件夹
#
# 说明:
#   - 递归统计，子文件夹里的 .txt 也算
#   - 文件名带空格、带中文都能正确统计
#   - 不统计隐藏目录（如 .git）里的文件，避免把仓库垃圾算进去
#
set -u

target="${1:-.}"

# 检查参数指向的是不是真实存在的目录
if [ ! -e "$target" ]; then
    echo "错误: '$target' 不存在" >&2
    exit 1
fi

if [ ! -d "$target" ]; then
    echo "错误: '$target' 不是文件夹（本脚本统计文件夹，单个文件请用 ls）" >&2
    exit 1
fi

# 核心就这一行:
#   find 找出所有 .txt 普通文件 -> wc -l 数出有几行（每行是一个文件路径）
count=$(find "$target" -type f -name '*.txt' -not -path '*/.*' | wc -l | tr -d ' ')

echo "文件夹: $target"
echo ".txt 文件数量: $count"

# 顺手把具体是哪些文件列出来，方便核对（文件多时只显示前 20 个）
if [ "$count" -gt 0 ]; then
    echo "清单:"
    find "$target" -type f -name '*.txt' -not -path '*/.*' | head -20 | sed 's/^/  /'
    if [ "$count" -gt 20 ]; then
        echo "  ...（共 $count 个，只列出前 20 个）"
    fi
fi
