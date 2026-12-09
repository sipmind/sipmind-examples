#!/usr/bin/env bash
# SIPmind REST API — curl examples. Usage: SIPMIND_API_KEY=sk-tenant-... ./curl_examples.sh
set -euo pipefail
BASE="https://sipmind.net/api/v1"
AUTH="Authorization: Bearer ${SIPMIND_API_KEY:?set SIPMIND_API_KEY}"

echo "== Latest 5 phone calls"
curl -s -H "$AUTH" "$BASE/calls?limit=5&channel=phone"

echo; echo "== Create a lead"
curl -s -X POST -H "$AUTH" -H "Content-Type: application/json" "$BASE/leads" \
  -d '{"name":"Maria Lopez","phone":"+13055550143","message":"Asked about teeth whitening","source":"api-example"}'

echo; echo "== Ask your agent a test question (nothing is sent to customers)"
curl -s -X POST -H "$AUTH" -H "Content-Type: application/json" "$BASE/agent/test" \
  -d '{"message":"What are your opening hours?"}'
echo
