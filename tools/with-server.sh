#!/usr/bin/env bash
# Serve ../docs on 127.0.0.1:8080 for the duration of the given command.
set -e
cd "$(dirname "$0")/../docs"
python3 -m http.server 8080 --bind 127.0.0.1 >/tmp/http.log 2>&1 &
PID=$!
trap 'kill $PID 2>/dev/null' EXIT
for i in 1 2 3 4 5 6 7 8 9 10; do curl -s -o /dev/null http://127.0.0.1:8080/ && break; sleep 0.3; done
cd ../tools
"$@"
