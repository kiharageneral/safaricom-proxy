# safaricom-proxy

V2Ray VMess-over-WebSocket server for Render, built for Safaricom SNI spoofing.

## Deploy

1. Push this folder to a GitHub repo.
2. Render -> New -> Blueprint -> select the repo. render.yaml does the rest.
3. Wait for the build. The log should print "starting v2ray on 0.0.0.0:10000".
4. Copy the service URL: https://<name>.onrender.com

## Rotate the UUID

Replace 16660c75-b4f8-43b0-91e3-012826625850 in config.json AND in the client
config with your own:

    python3 -c "import uuid; print(uuid.uuid4())"

## Notes

- Render terminates TLS. The container speaks plain ws. Never set
  "security": "tls" server-side.
- Free plan sleeps after ~15 min idle and takes ~60s to wake.
- onrender.com is NOT zero-rated on Safaricom. The client spoofs the SNI;
  see client/README notes.
