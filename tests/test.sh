#!/bin/bash
set -euo pipefail

mkdir -p /logs/verifier

# Run tests and generate CTRF report
pytest \
  /tests/test_outputs.py \
  --json-ctrf=/logs/verifier/ctrf.json

# Write reward based on pytest exit code
EXIT_CODE=$?

if [ $EXIT_CODE -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit $EXIT_CODE