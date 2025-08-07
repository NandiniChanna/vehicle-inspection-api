from app import bcrypt
from app.models import User
from app import db
from flask_jwt_extended import create_access_token
from flask import jsonify

def hash_password(password):
    return bcrypt.generate_password_hash(password).decode('utf-8')

def check_password(password, hashed):
    return bcrypt.check_password_hash(hashed, password)

def register_user(username, password):
    if User.query.filter_by(username=username).first():
        return {"msg": "Username already exists"}, 409
    new_user = User(username=username, password_hash=hash_password(password))
    db.session.add(new_user)
    db.session.commit()
    return {"msg": "User registered successfully"}, 201

def authenticate_user(username, password):
    user = User.query.filter_by(username=username).first()
    if user and check_password(password, user.password_hash):
        access_token = create_access_token(identity=user.id)
        return jsonify(access_token=access_token), 200
    return {"msg": "Invalid username or password"}, 401
