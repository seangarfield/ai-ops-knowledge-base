#!/usr/bin/env bash
set -euo pipefail

echo "=== System Check ==="
echo "Date: $(date)"
echo "User: $(whoami)"
echo "OS: $(uname -a)"
echo "Python: $(python3 --version 2>/dev/null || echo 'python3 not found')"
echo "Node: $(node --version 2>/dev/null || echo 'node not found')"
echo "Git: $(git --version 2>/dev/null || echo 'git not found')"
