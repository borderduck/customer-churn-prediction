
from flask import Flask, request, jsonify, send_from_directory
import util
import os

CLIENT_FOLDER = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../client")
)

app = Flask(
    __name__,
    static_folder=CLIENT_FOLDER,
    static_url_path=""
)

@app.route('/')
def home():
    return send_from_directory(CLIENT_FOLDER, 'app.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        customer_data = request.get_json()

        if not customer_data:
            return jsonify({'error': 'No customer data received'}), 400

        result = util.predict_churn(customer_data)
        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print('Starting server for Customer Churn prediction...')
    app.run(debug=False)
