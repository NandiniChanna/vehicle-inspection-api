from flask import Blueprint, request
from app.utils.auth import register_user, authenticate_user
import logging

auth_bp = Blueprint('auth', __name__, url_prefix='/')

@auth_bp.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return {"msg": "Username and password are required"}, 400

    logging.info(f"POST /signup - {username}")
    return register_user(username, password)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return {"msg": "Username and password are required"}, 400

    logging.info(f"POST /login - {username}")
    return authenticate_user(username, password)
