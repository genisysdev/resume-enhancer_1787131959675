from flask import Blueprint, jsonify, request
from backend.app import mongo
from backend.models.domain import Domain

domains_bp = Blueprint('domains', __name__)

# Placeholder for initial domain data
initial_domains_list = [
    {"name": "Software Development"},
    {"name": "Data Science"},
    {"name": "Project Management"},
    {"name": "Marketing"},
    {"name": "Human Resources"}
]

@domains_bp.route('/', methods=['GET'])
def get_domains():
    # Ensure initial domains are present in DB if not already
    if mongo.db.domains.count_documents({}) == 0:
        mongo.db.domains.insert_many(initial_domains_list)

    domains = list(mongo.db.domains.find({}, {'_id': 0}))
    return jsonify(domains), 200
