import subprocess
import threading
import time
from flask import Flask, request, Response, make_response
import os

app = Flask(__name__)

# Configuration for V2Ray
V2RAY_CONFIG_PATH = os.path.join(os.path.dirname(__file__), 'config.json')
V2RAY_BIN_PATH = '/usr/local/bin/v2ray'

def start_v2ray():
    """Starts V2Ray in the background."""
    try:
        # Check if v2ray binary exists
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
        
        # Keep the thread alive so V2Ray keeps running
        while True:
            time.sleep(1)
    except Exception as e:
        print(f"Failed to start V2Ray: {e}")

# Start V2Ray in a separate thread when the app starts
v2ray_thread = threading.Thread(target=start_v2ray, daemon=True)
v2ray_thread.start()

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    """
    This function intercepts all HTTP requests.
    For Safaricom free bundle bypass, we mask the User-Agent 
    to look like a standard mobile browser or Safaricom's own app.
    """
    
    # Get the original request headers
    headers = dict(request.headers)
    
    # Modify headers to bypass billing checks
    # Option 1: Mask as a standard mobile browser
    headers['User-Agent'] = 'Mozilla/5.0 (Linux; Android 10; SM-G975F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.120 Mobile Safari/537.36'
    
    # Option 2: Add headers that might trick the gateway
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
