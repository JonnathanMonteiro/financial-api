from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Transaction
 
trans_bp = Blueprint('transactions', __name__)
 
@trans_bp.route('/', methods=['GET'])
@jwt_required()
def get_transactions():
    user_id = get_jwt_identity()
    transactions = Transaction.query.filter_by(user_id=user_id).all()
    result = [{'id': t.id, 'type': t.type, 'amount': t.amount,
               'description': t.description, 'date': str(t.date)}
              for t in transactions]
    return jsonify(result)
 
@trans_bp.route('/', methods=['POST'])
@jwt_required()
def add_transaction():
    user_id = get_jwt_identity()
    data = request.get_json()
    t = Transaction(user_id=user_id, type=data['type'],
                    amount=data['amount'], description=data.get('description', ''))
    db.session.add(t)
    db.session.commit()
    return jsonify({'message': 'Transaction added', 'id': t.id}), 201
