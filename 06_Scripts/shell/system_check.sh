#!/usr/bin/env bash
set -euo pipefail

# 中文注释：快速检查当前机器的基础运行环境
echo "=== System Check ==="
echo "Date: $(date)"
echo "User: $(whoami)"
echo "OS: $(uname -a)"
# 中文注释：依赖不存在时打印友好提示，避免脚本中断
echo "Python: $(python3 --version 2>/dev/null || echo 'python3 not found')"
echo "Node: $(node --version 2>/dev/null || echo 'node not found')"
echo "Git: $(git --version 2>/dev/null || echo 'git not found')"
