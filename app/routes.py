from flask import Blueprint, jsonify


main = Blueprint("main", __name__)

@main.route("/index", methods=["GET"])
def index():
    return "You've arrived"

@main.route("/health", methods=["GET"])
def health_check():
    return jsonify({'status':'healthy'}), 200

    
@main.route('/search', methods=["POST","GET"])
def man_search():
    pass    

@main.route('/profile', methods=["GET"])
def view_prof():
    pass
    


