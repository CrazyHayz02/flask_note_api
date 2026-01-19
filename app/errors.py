from flask import Blueprint, jsonify

errors = Blueprint("errors", __name__)

@errors.app_errorhandler(404)
def not_found(e):
    return jsonify(error="Not found"), 404

@errors.app_errorhandler(500)
def server_error(e):
    return jsonify(error="Server error"), 500
