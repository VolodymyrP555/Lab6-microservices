from flask import Flask, jsonify

app = Flask(__name__)

accounts = {
    14: {
        "name": "ATM User",
        "balance": 5000
    }
}


@app.route('/account/<int:account_id>', methods=['GET'])
def get_account(account_id):
    account = accounts.get(account_id)

    if account:
        return jsonify(account)

    return jsonify({"error": "Account not found"}), 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)