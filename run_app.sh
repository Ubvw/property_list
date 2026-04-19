#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if ! command -v python3 >/dev/null 2>&1; then
    echo ""
    echo "Could not find python3. Install Python 3.10 or newer from https://www.python.org/downloads/"
    echo ""
    exit 1
fi

VENV_PY="$SCRIPT_DIR/.venv/bin/python"

if [[ ! -x "$VENV_PY" ]]; then
    echo "Creating virtual environment in .venv ..."
    python3 -m venv "$SCRIPT_DIR/.venv"
fi

echo "Upgrading pip ..."
"$VENV_PY" -m pip install --upgrade pip

echo "Installing packages from requirements.txt ..."
"$VENV_PY" -m pip install -r "$SCRIPT_DIR/requirements.txt"

echo "Starting Streamlit ..."
exec "$VENV_PY" -m streamlit run "$SCRIPT_DIR/app.py"
