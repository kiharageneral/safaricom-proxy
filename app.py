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

@app.route('/')
def index():
    return "Proxy is running."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
