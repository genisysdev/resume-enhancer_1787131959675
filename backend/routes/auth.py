from flask import Blueprint, request, jsonify, current_app
from backend.app import mongo
from backend.models.user import User
from backend.utils.jwt_utils import generate_token
from bson.objectid import ObjectId

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"message": "Email and password are required"}), 400

    if mongo.db.users.find_one({"email": email}):
        return jsonify({"message": "User with this email already exists"}), 409

    new_user = User(email, password)
    mongo.db.users.insert_one(new_user.to_dict())

    return jsonify({"message": "User registered successfully"}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"message": "Email and password are required"}), 400

    user_data = mongo.db.users.find_one({"email": email})

    if user_data:
        # Create a temporary User object to utilize the check_password method.
        # The password parameter here is not stored, only used for hashing comparison.
        temp_user = User(user_data['email'], 'dummy_password_for_init')
        temp_user.password_hash = user_data['password_hash'] # Assign the actual stored hash

        if temp_user.check_password(password):
            token = generate_token(str(user_data['_id']))
            return jsonify({"message": "Login successful", "token": token}), 200

    return jsonify({"message": "Invalid credentials"}), 401