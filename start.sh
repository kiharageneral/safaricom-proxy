#!/bin/sh
sed "s/10000/${PORT:-10000}/" /app/config.json > /tmp/config.json
exec v2ray run -config /tmp/config.json
