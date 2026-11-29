#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${GRANTPULSE_BASE_URL:-https://grants.listingrail.com}"

echo "# 1. Live federal grant stats"
curl -s "${BASE_URL}/api/stats" | python3 -m json.tool | head -n 25

echo "# 2. Live 501(c)(3) nonprofit grants JSON"
curl -s "${BASE_URL}/api/grants?eligibility=nonprofit-501c3&limit=5" | python3 -m json.tool | head -n 30

echo "# 3. Free 25-row CSV export"
curl -sL "${BASE_URL}/api/grants/export.csv?eligibility=small-business-sbir" | head -n 6
