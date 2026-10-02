
from flask import Flask, jsonify, send_from_directory
from pathlib import Path

from backend.routes.roadmap_routes import roadmap_bp
from backend.routes.progress_routes import progress_bp
from backend.routes.recommendation_routes import recommendation_bp

app = Flask(__name__)

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

# Register blueprints
app.register_blueprint(roadmap_bp)
app.register_blueprint(progress_bp)
app.register_blueprint(recommendation_bp)


@app.route("/")
def home():
    return jsonify({
        "message": "Career Recommendation System API is running!"
    })


@app.route("/api/test")
def test_api():
    return jsonify({
        "status": "success",
        "message": "Backend API is working!"
    })


@app.route("/roadmap")
def roadmap_page():
    return send_page("roadmap.html")


@app.route("/career-ai")
def career_ai_page():
    return send_page("career_ai.html")


def send_page(filename):
    file_path = FRONTEND_DIR / filename

    if not file_path.exists():
        return jsonify({
            "status": "error",
            "message": f"{filename} file not found"
        }), 404

    return send_from_directory(FRONTEND_DIR, filename)


if __name__ == "__main__":
    app.run(debug=True)