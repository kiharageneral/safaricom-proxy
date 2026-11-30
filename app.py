from flask import Flask, request, Response
import requests
import urllib3

# Disable SSL warnings if you encounter certificate issues
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH'])
def proxy(path):
    # Get the target URL from the request
    # We assume the client sends the full URL in the path or we construct it
    # For HTTP Custom, we will send the full URL in the request body or header
    
    # Simple approach: Proxy any request to the internet
    # Note: This is a basic proxy. For better performance, you might need a more robust library like 'aiohttp'
    
    try:
        # Construct the target URL based on the request
        # If the client sends a full URL in the 'Host' header or path, we use that.
        # For simplicity, we will proxy based on the 'Host' header sent by HTTP Custom
        
        target_url = request.url
        if not target_url.startswith('http'):
            target_url = 'https://' + target_url
            
        # Fetch the content from the target
        resp = requests.request(
            method=request.method,
            url=target_url,
            headers={key: value for key, value in request.headers if key.lower() != 'host'},
            data=request.get_data(),
            allow_redirects=True,
            verify=False # Verify=False to bypass SSL errors if using self-signed certs
        )
        
        # Return the response
        excluded_headers = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']
        headers = [(name, value) for (name, value) in resp.raw.headers if name.lower() not in excluded_headers]
        
        return Response(resp.content, resp.status_code, headers)
        
    except Exception as e:
        return Response(f"Error: {str(e)}", status=500)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
