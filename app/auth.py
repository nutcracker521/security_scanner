print("auth.py imported")

from flask import Blueprint
from flask import request
from flask import jsonify
from .models import User
from werkzeug.security import check_password_hash

auth = Blueprint("auth", __name__)

@auth.route('/login', methods=["POST"])
def user_login():
    from flask import current_app
    print("REQUEST APP ID:", id(current_app))
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"message":"Invalid JSON"}), 400
    
    username = data.get("username")
    password = data.get("password")

    user = User.query.filter_by(username=request.json["username"]).first()
    
    if not user or not request.json['password']==user.password:
        return jsonify({'message':'Please check credentials then try again!'}), 401
    
 
    return jsonify({"message":"Login Successful!"})
    
@auth.route('/register', methods=["GET","POST"])
def user_register():
    pass
    
    
    