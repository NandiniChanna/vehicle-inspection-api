from . import db

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

class Inspection(db.Model):
    __tablename__ = 'inspections'

    id = db.Column(db.Integer, primary_key=True)
    vehicle_number = db.Column(db.String(20), nullable=False)
    inspected_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    damage_report = db.Column(db.Text, nullable=False)
    status = db.Column(db.Enum('pending', 'reviewed', 'completed'), default='pending')
    image_url = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())
