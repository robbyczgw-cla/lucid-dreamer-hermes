#!/bin/bash
# Lucid Dreamer for Hermes — installer
set -e

HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
LUCID_HOME="$HERMES_HOME/lucid"

echo "🧠 Lucid Dreamer for Hermes — installer"
echo "HERMES_HOME: $HERMES_HOME"
echo ""

# Check Hermes is installed
if [ ! -f "$HERMES_HOME/config.yaml" ]; then
  echo "❌ Hermes not found at $HERMES_HOME — install Hermes Agent first."
  exit 1
fi

# Create directories
mkdir -p "$LUCID_HOME/memory/review"
mkdir -p "$LUCID_HOME/prompts"
mkdir -p "$LUCID_HOME/scripts"
mkdir -p "$LUCID_HOME/docs"

# Copy files (if installing from cloned repo)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp "$SCRIPT_DIR/prompts/"*.md "$LUCID_HOME/prompts/"
cp "$SCRIPT_DIR/scripts/"*.py "$LUCID_HOME/scripts/"
if [ -d "$SCRIPT_DIR/docs" ]; then
  cp "$SCRIPT_DIR/docs/"*.md "$LUCID_HOME/docs/" 2>/dev/null || true
fi

# Config
if [ ! -f "$LUCID_HOME/lucid.config.json" ]; then
  cp "$SCRIPT_DIR/lucid.config.example.json" "$LUCID_HOME/lucid.config.json"
  echo "📝 Config created at $LUCID_HOME/lucid.config.json — edit before first run."
else
  echo "✅ Config already exists — skipping."
fi

# Test extractor
echo ""
echo "🔍 Testing session extractor..."
python3 "$LUCID_HOME/scripts/extract_sessions.py" 1

echo ""
echo "✅ Lucid Dreamer installed at $LUCID_HOME"
echo ""
echo "Next steps:"
echo "  1. Edit $LUCID_HOME/lucid.config.json"
echo "  2. Review memory governance config:"
echo "       memory_governance.canonical_policy.type: none|file|fact_store|graph"
echo "       docs/memory-governance.md explains the backend-agnostic placement gate"
echo "  3. Set up cron jobs via Hermes:"
echo "       '02:45 Vienna: run pre-flight-flush'"
echo "       '03:00 Vienna: run nightly-review'"
echo "       Optional: weekly run of prompts/weekly-memory-audit.md"
