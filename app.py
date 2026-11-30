from flask import Flask, request, Response
import urllib.request
import json

app = Flask(__name__)

@app.route('/')
def index():
    return "Proxy is Running"

@app.route('/health')
def health():
    return "OK", 200

@app.route('/proxy', methods=['GET', 'POST'])
def proxy():
    try:
        url = request.args.get('url')
        if not url:
            return Response("Missing 'url' parameter", status=400)
        
        # Simple proxy logic (you can expand this)
        req = urllib.request.Request(url)
        req.add_header('User-Agent', 'SafaricomProxy/1.0')
        
        # Forward headers
        for key, value in request.headers:
            if key.lower() not in ['host', 'content-length']:
                req.add_header(key, value)
        
        response = urllib.request.urlopen(req)
        data = response.read()
        
        return Response(data, status=response.status, 
                        content_type=response.headers.get('Content-Type', 'text/html'))
                        
    except Exception as e:
        return Response(f"Error: {str(e)}", status=500)

if __name__ == '__main__':
    # Listen on port 8080 as required by Render's free tier internal mapping
    app.run(host='0.0.0.0', port=8080)
