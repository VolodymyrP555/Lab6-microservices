from flask import Flask, request, jsonify
import requests

app = Flask(__name__)


@app.route('/transaction', methods=['POST'])
def create_transaction():
    data = request.json

    account_id = data['account_id']
    amount = data['amount']

    response = requests.get(
        f'http://account_service:5000/account/{account_id}'
    )

    if response.status_code != 200:
        return jsonify({"error": "Account not found"}), 404

    account = response.json()

    if account['balance'] < amount:
        return jsonify({"error": "Insufficient funds"}), 400

    return jsonify({
        "message": "Transaction successful",
        "withdrawn": amount
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)