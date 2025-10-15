# backend/app.py
"""
Main Flask application. Registers Blueprints and runs server.
"""

import os
from flask import Flask, jsonify
from dotenv import load_dotenv
from flask_cors import CORS

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

app = Flask(__name__)
CORS(app)

# Import and register routes
from routes.products import bp as products_bp
from routes.verify import bp as verify_bp
from routes.transfer import bp as transfer_bp

app.register_blueprint(products_bp, url_prefix="/")
app.register_blueprint(verify_bp, url_prefix="/")
app.register_blueprint(transfer_bp, url_prefix="/")

@app.route("/")
def index():
    return jsonify({"service": "ResQTech backend", "status": "ok"})

if __name__ == "__main__":
    # Run dev server
    app.run(host="0.0.0.0", port=5000, debug=True)