#!/bin/bash
# Compatibility wrapper for the LineageOS 23.2 Python makefile generator.
set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec python3 "${SCRIPT_DIR}/setup-makefiles.py" "$@"
