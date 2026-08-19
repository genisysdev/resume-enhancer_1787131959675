import os
from flask import Flask, jsonify
from flask_pymongo import PyMongo
from dotenv import load_dotenv
from .config import Config
from .routes.auth import auth_bp
from .routes.domains import domains_bp
from flask_cors import CORS # Import CORS

load_dotenv()

app = Flask(__name__)
app.config.from_object(Config)
CORS(app) # Enable CORS for all routes

mongo = PyMongo(app)

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(domains_bp, url_prefix='/api/domains')

@app.route('/')
def index():
    return jsonify({"message": "Welcome to the Resume Enhancer Backend API!"})

if __name__ == '__main__':
    app.run(debug=True)