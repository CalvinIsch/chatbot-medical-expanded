#!/usr/bin/env bash
# Download the paper's archive into data/ (gitignored) and verify it.
set -euo pipefail
cd "$(dirname "$0")/.."; mkdir -p data
[ -f data/archive.zip ] || curl -sSfL -o data/archive.zip \
  "https://zenodo.org/api/records/22036925/files/LLM_Patient_Facing_Safety-v1.0.zip/content"
echo "bf434f2c1c7b13b888b1eb8606356299  data/archive.zip" | md5sum -c -
unzip -q -n data/archive.zip -d data
