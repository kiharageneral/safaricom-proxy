import subprocess
import threading
import time
from flask import Flask, request, Response
import requests
import os
import json
from flask_sock import Sock

app = Flask(__name__)
sock = Sock(app)

# Configuration for V2Ray
V2RAY_CONFIG_PATH = os.path.join(os.path.dirname(__file__), 'config.json')
V2RAY_BIN_PATH = '/usr/local/bin/v2ray'

def start_v2ray():
    """Starts V2Ray in the background."""
    try:
        if not os.path.exists(V2RAY_BIN_PATH):
            print(f"Error: V2Ray binary not found at {V2RAY_BIN_PATH}")
            return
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

@sock.route('/ws')
def ws(ws):
    """Handle WebSocket connections."""
    while True:
        data = ws.receive()
        if data is None:
            break
        # Process WebSocket data here
        ws.send(data)

@app.route('/')
def index():
    return "Proxy is running."

if __name__ == '__main__':
    # Run Flask on port 8080 (Render default)
    app.run(host='0.0.0.0', port=10000)
