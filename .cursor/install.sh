#!/usr/bin/env bash
# Idempotent bootstrap for the a-share-mcp Cloud Agent environment.
# Installs the uv package manager (if missing) and syncs project dependencies
# into a local .venv from uv.lock.
set -euo pipefail

if ! command -v uv >/dev/null 2>&1; then
  export PATH="$HOME/.local/bin:$PATH"
fi

if ! command -v uv >/dev/null 2>&1; then
  echo "uv not found; installing uv..."
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
fi

echo "uv version: $(uv --version)"

# Create the virtualenv and install locked dependencies. Safe to re-run.
uv sync

echo "Environment ready. Run the MCP server with: uv run python mcp_server.py"
