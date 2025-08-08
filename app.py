from flask import Flask, request, jsonify

app = Flask(__name__)
# Welcome route for root URL
@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Welcome to the Flask User API. Use /users to interact."}), 200


# In-memory storage
users = {}

# GET - Fetch all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

# GET - Fetch a specific user
@app.route('/users/<user_id>', methods=['GET'])
def get_user(user_id):
    if user_id in users:
        return jsonify({user_id: users[user_id]}), 200
    return jsonify({"error": "User not found"}), 404

# POST - Create a new user
@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    user_id = str(data.get("id"))
    if not user_id or user_id in users:
        return jsonify({"error": "Invalid or duplicate ID"}), 400
    users[user_id] = data
    return jsonify({"message": "User created", "user": data}), 201

# PUT - Update an existing user
@app.route('/users/<user_id>', methods=['PUT'])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    data = request.json
    users[user_id].update(data)
    return jsonify({"message": "User updated", "user": users[user_id]}), 200

# DELETE - Remove a user
@app.route('/users/<user_id>', methods=['DELETE'])
def delete_user(user_id):
    if user_id in users:
        del users[user_id]
        return jsonify({"message": "User deleted"}), 200
    return jsonify({"error": "User not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)
