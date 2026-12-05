#!/usr/bin/env bash
# Unit tests, then: are the generated overrides current for this game dir?
# Usage: tools/check.sh <Stellaris install or snapshot export>
set -euo pipefail
cd "$(dirname "$0")"
python3 -m unittest -q
python3 build.py --game-dir "${1:?game dir}" --check
