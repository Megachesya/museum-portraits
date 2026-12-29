#!/usr/bin/env bash
# Python 3.12+; about one minute.
set -euo pipefail
cd "$(dirname "$0")"
python3 -m venv .venv && . .venv/bin/activate && pip -q install -r requirements.txt
python match_images.py
