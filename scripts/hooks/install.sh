#!/usr/bin/env bash
# Install the pre-commit gate into .git/hooks.
set -euo pipefail

root="$(git rev-parse --show-toplevel)"
target="$root/.git/hooks/pre-commit"
source="$root/scripts/hooks/pre-commit"

if [ ! -f "$source" ]; then
  echo "missing $source" >&2
  exit 1
fi

if [ -e "$target" ] && [ ! -L "$target" ]; then
  echo "refusing to overwrite $target; move it first" >&2
  exit 1
fi

ln -sf "$source" "$target"
chmod +x "$source"
echo "installed $target -> $source"
