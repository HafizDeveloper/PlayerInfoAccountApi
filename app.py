from flask import Flask, request, jsonify
import requests
import json

app = Flask(__name__)

# API endpoint for player information
PLAYER_INFO_URL = "https://info-ob49.vercel.app/"

@app.route('/api/account/', methods=['GET'])
def get_player_info():
    uid = request.args.get('uid')
    region = request.args.get('region')

    if not uid or not region:
        return jsonify({"error": "Missing uid or region parameter"}), 400

    try:
        # Build the API URL
        api_url = PLAYER_INFO_URL.format(region=region.lower(), uid=uid)

        # Make request to the actual API
        response = requests.get(api_url, timeout=10)

        if response.status_code == 200:
            data = response.json()
            return jsonify(data)
        else:
            return jsonify({"error": f"API returned status {response.status_code}", "message": response.text}), response.status_code

    except requests.exceptions.RequestException as e:
        return jsonify({"error": "Request failed", "message": str(e)}), 500
    except Exception as e:
        return jsonify({"error": "Internal server error", "message": str(e)}), 500

@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Player Info API", "endpoint": "/api/account/?uid=<uid>&region=<region>"})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
