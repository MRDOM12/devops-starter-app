
from flask import Flask, jsonify

# Create the Flask application
app = Flask(__name__)


# Home endpoint
@app.route("/")
def home():
    return "Welcome to DevOps Starter Application!"


# Health check endpoint
@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })


# Application information endpoint
@app.route("/api/info")
def app_info():
    return jsonify({
        "application": "DevOps Starter Application",
        "version": "1.0",
        "environment": "development"
    })


# Start the application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
