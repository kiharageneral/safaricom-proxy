import subprocess
import threading
import time
from flask import Flask, request, Response
from flask_sock import Sock
import os

app = Flask(__name__)
sock = Sock(app)  # Initialize Flask-SocketIO or Flask-Sock depending on your choice. 
                  # Note: 'flask-sock' is a lightweight alternative to Flask-SocketIO.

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

@sock.route('/ws')
def ws_socket(sock):
    """Handle WebSocket connections from V2Ray."""
    while True:
        data = sock.receive()
        if data is None:
            break
        # You can process the data here if needed
        # For a simple proxy, you might just pass it through or log it
        print(f"Received WebSocket data: {data}")
        # Example: echo back or forward to V2Ray local SOCKS port
        # This is a simplified example. A real proxy would forward traffic.
        sock.send(data)

if __name__ == '__main__':
    # Render expects the app to listen on the PORT environment variable, defaulting to 10000
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)
