#!/bin/sh
# Vercel's build command. The pages need Python 3.10 or newer and openpyxl (team/linkedin.xlsx), which the
# build machine may not have as "python3", so this finds or fetches them and then runs tools/deploy.py.
set -e
PKG="openpyxl==3.1.5"

if command -v uv >/dev/null 2>&1; then
  exec uv run --no-project --python 3.12 --with "$PKG" python tools/deploy.py
fi

for py in python3.14 python3.13 python3.12 python3.11 python3.10 python3; do
  if command -v "$py" >/dev/null 2>&1 && "$py" -c 'import sys; sys.exit(sys.version_info < (3, 10))'; then
    env_dir="$(mktemp -d)/venv"
    "$py" -m venv "$env_dir"
    "$env_dir/bin/python" -m pip install --quiet "$PKG"
    exec "$env_dir/bin/python" tools/deploy.py
  fi
done

echo "No Python 3.10 or newer found: the site cannot be built." >&2
exit 1
