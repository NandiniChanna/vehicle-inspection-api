import os

class Config:
    SECRET_KEY = 'super-secret-key'
    JWT_SECRET_KEY = 'jwt-secret-key'
    SQLALCHEMY_DATABASE_URI = 'mysql+mysqlconnector://inspection_user:securepass123@localhost:3306/inspection_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
