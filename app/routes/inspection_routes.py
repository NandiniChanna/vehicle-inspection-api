# from flask import Blueprint

# inspection_bp = Blueprint('inspection', __name__, url_prefix='/inspection')

from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Inspection
import logging
import re

inspection_bp = Blueprint('inspection', __name__, url_prefix='/inspection')


def is_valid_image_url(url):
    return re.match(r'^https?:\/\/.*\.(jpg|jpeg|png)$', url, re.IGNORECASE)


@inspection_bp.route('', methods=['POST'])
@jwt_required()
def create_inspection():
    user_id = get_jwt_identity()
    data = request.get_json()

    vehicle_number = data.get('vehicle_number')
    damage_report = data.get('damage_report')
    image_url = data.get('image_url')

    # Input validation
    if not vehicle_number or not damage_report or not image_url:
        return jsonify({'msg': 'All fields are required'}), 400

    if not is_valid_image_url(image_url):
        return jsonify({'msg': 'Invalid image URL. Must end with .jpg, .jpeg, or .png'}), 400

    # Log request
    logging.info(f"POST /inspection - user_id={user_id}")

    try:
        inspection = Inspection(
            vehicle_number=vehicle_number,
            damage_report=damage_report,
            image_url=image_url,
            inspected_by=user_id
        )
        db.session.add(inspection)
        db.session.commit()

        return jsonify({'msg': 'Inspection created', 'id': inspection.id}), 201

    except Exception as e:
        logging.error(f"Error creating inspection: {str(e)}")
        db.session.rollback()
        return jsonify({'msg': 'Server error'}), 500

@inspection_bp.route('/<int:inspection_id>', methods=['GET'])
@jwt_required()
def get_inspection_by_id(inspection_id):
    user_id = get_jwt_identity()

    logging.info(f"GET /inspection/{inspection_id} - user_id={user_id}")

    try:
        inspection = Inspection.query.filter_by(id=inspection_id, inspected_by=user_id).first()

        if not inspection:
            return jsonify({'msg': 'Inspection not found or access denied'}), 404

        return jsonify({
            'id': inspection.id,
            'vehicle_number': inspection.vehicle_number,
            'damage_report': inspection.damage_report,
            'status': inspection.status,
            'image_url': inspection.image_url,
            'created_at': inspection.created_at
        }), 200

    except Exception as e:
        logging.error(f"Error fetching inspection: {str(e)}")
        return jsonify({'msg': 'Server error'}), 500

@inspection_bp.route('/<int:inspection_id>', methods=['PATCH'])
@jwt_required()
def update_inspection_status(inspection_id):
    user_id = get_jwt_identity()
    data = request.get_json()

    new_status = data.get('status')

    if new_status not in ['reviewed', 'completed']:
        return jsonify({'msg': 'Invalid status'}), 400

    logging.info(f"PATCH /inspection/{inspection_id} - user_id={user_id} - new_status={new_status}")

    try:
        inspection = Inspection.query.filter_by(id=inspection_id, inspected_by=user_id).first()

        if not inspection:
            return jsonify({'msg': 'Inspection not found or access denied'}), 404

        inspection.status = new_status
        db.session.commit()

        return jsonify({'msg': f'Status updated to {new_status}'}), 200

    except Exception as e:
        logging.error(f"Error updating status: {str(e)}")
        db.session.rollback()
        return jsonify({'msg': 'Server error'}), 500

@inspection_bp.route('', methods=['GET'])
@jwt_required()
def get_inspections():
    user_id = get_jwt_identity()
    status_filter = request.args.get('status')

    logging.info(f"GET /inspection?status={status_filter} - user_id={user_id}")

    try:
        query = Inspection.query.filter_by(inspected_by=user_id)

        if status_filter:
            if status_filter not in ['pending', 'reviewed', 'completed']:
                return jsonify({'msg': 'Invalid status filter'}), 400
            query = query.filter_by(status=status_filter)

        inspections = query.order_by(Inspection.created_at.desc()).all()

        return jsonify([
            {
                'id': i.id,
                'vehicle_number': i.vehicle_number,
                'damage_report': i.damage_report,
                'status': i.status,
                'image_url': i.image_url,
                'created_at': i.created_at
            } for i in inspections
        ]), 200

    except Exception as e:
        logging.error(f"Error fetching inspections: {str(e)}")
        return jsonify({'msg': 'Server error'}), 500
