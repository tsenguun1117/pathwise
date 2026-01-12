"""
Pathwise - Production Server
Serves the app and handles Grok API calls
"""

from flask import Flask, request, jsonify, send_from_directory
import requests as req
import os

app = Flask(__name__, static_folder='static')

GROK_API_URL = "https://api.x.ai/v1/chat/completions"

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/api/generate', methods=['POST', 'OPTIONS'])
def generate():
    # Handle CORS preflight
    if request.method == 'OPTIONS':
        response = jsonify({'status': 'ok'})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
        response.headers.add('Access-Control-Allow-Methods', 'POST')
        return response
    
    try:
        data = request.json
        api_key = data.get('api_key')
        prompt = data.get('prompt')
        
        if not api_key or not prompt:
            return jsonify({'error': 'Missing api_key or prompt'}), 400
        
        print(f"[Pathwise] Calling Grok API...")
        
        # Call Grok API
        response = req.post(
            GROK_API_URL,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}",
            },
            json={
                "model": "grok-4-1-fast-reasoning",
                "messages": [{"role": "user", "content": prompt}]
            },
            timeout=120
        )
        
        print(f"[Pathwise] Grok status: {response.status_code}")
        
        if response.status_code != 200:
            return jsonify({'error': response.text}), response.status_code
        
        grok_response = response.json()
        content = grok_response["choices"][0]["message"]["content"]
        
        print(f"[Pathwise] Success!")
        
        result = jsonify({'content': content})
        result.headers.add('Access-Control-Allow-Origin', '*')
        return result
        
    except Exception as e:
        print(f"[Pathwise] Error: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    app.run(host='0.0.0.0', port=port)
