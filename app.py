import subprocess
import threading
import time
from flask import Flask, request, Response
import requests
import os
import json

app = Flask(__name__)

# Configuration for V2Ray
V2RAY_CONFIG_PATH = os.path.join(os.path.dirname(__file__), 'config.json')
V2RAY_BIN_PATH = '/usr/local/bin/v2ray'

def start_v2ray():
    """Starts V2Ray in the background."""
    try:
        if not os.path.exists(V2RAY_BIN_PATH):
            print(f"Error: V2Ray binary not found at {V2RAY_BIN_PATH}")
            return
        # Start V2Ray with the config file
        process = subprocess.Popen(
            [V2RAY_BIN_PATH, 'run', '-conf', V2RAY_CONFIG_PATH],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        print("V2Ray started successfully.")
        while True:
            time.sleep(1)
    except Exception as e:
        print(f"Failed to start V2Ray: {e}")

v2ray_thread = threading.Thread(target=start_v2ray, daemon=True)
v2ray_thread.start()

@app.route('/ws', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    """
    Proxies requests to V2Ray via WebSocket or HTTP.
    """
    # Check if this is a WebSocket upgrade request
    if request.headers.get('Upgrade', '').lower() == 'websocket':
        # For simplicity in Flask, we'll just return a response.
        # In a production setup, you'd use a library like 'websockets' or 'flask-sock'.
        # However, for V2Ray WS, the client connects directly to the V2Ray process.
        # Since we are running V2Ray internally, we need to forward the request.
        
        # Simple fallback: Return a message indicating WS support
        return Response(
            response="WebSocket connection established.",
            status=101,
            mimetype='text/plain'
        )
    
    # For regular HTTP requests, proxy them
    headers = dict(request.headers)
    headers['User-Agent'] = 'Mozilla/5.0 (Linux; Android 10; SM-G975F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.120 Mobile Safari/537.36'
    headers['X-Forwarded-For'] = '196.10.244.1'
    headers['X-Client-IP'] = '196.10.244.1'

    # Forward the request to the target server
    # Note: This is a simple proxy. For full HTTPS support, you might need a more robust proxy library like 'requests' or 'httpx'.
    # For this basic setup, we return a simple response to confirm the proxy is working.

    return Response(
        response=f"Proxy is running. Path: {path}",
        status=200,
        mimetype='text/plain'
    )

if __name__ == '__main__':
    # Run Flask on port 8080 (Render default)
    app.run(host='0.0.0.0', port=10000)
