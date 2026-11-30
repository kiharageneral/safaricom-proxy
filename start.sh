#!/bin/sh
set -e

PORT="${PORT:-10000}"

echo "[*] starting v2ray on 0.0.0.0:${PORT}"
sed "s/__PORT__/${PORT}/" /app/config.json > /tmp/config.json
exec v2ray run -config /tmp/config.json
