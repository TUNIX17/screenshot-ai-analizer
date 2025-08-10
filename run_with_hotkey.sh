#!/bin/bash

echo "🤖 Screenshot AI Analyzer with Gemini 2.5 Pro"
echo "=============================================="
echo "Starting with sudo to enable global '+' hotkey..."
echo ""
echo "✨ Features:"
echo "  - Press '+' key anywhere to capture & analyze"
echo "  - View results at http://localhost:8000"
echo "  - Automatic question detection in images"
echo "  - AI-powered answers with Gemini 2.5 Pro"
echo ""
echo "Press Ctrl+C to quit"
echo "=============================================="

# Get the current directory path
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_PYTHON="$SCRIPT_DIR/venv/bin/python"

# Run with sudo using the venv python directly
sudo -E "$VENV_PYTHON" run.py