
from flask import Flask, jsonify, send_from_directory
from pathlib import Path

from backend.routes.roadmap_routes import roadmap_bp
from backend.routes.progress_routes import progress_bp
from backend.routes.recommendation_routes import recommendation_bp
from backend.routes.auth_routes import auth_bp


app = Flask(__name__)

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

# Register blueprints
app.register_blueprint(roadmap_bp)
app.register_blueprint(progress_bp)
app.register_blueprint(auth_bp)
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

@app.route("/register")
def register_page():
    html_file = BASE_DIR / "frontend" / "register.html"

    if not html_file.exists():
        return "ERROR: register.html file not found", 404

    return html_file.read_text(encoding="utf-8"), 200, {
        "Content-Type": "text/html; charset=utf-8"
    }
    
@app.route("/login")
def login_page():
    html_file = BASE_DIR / "frontend" / "login.html"

    if not html_file.exists():
        return "ERROR: login.html file not found", 404

    return html_file.read_text(encoding="utf-8"), 200, {
        "Content-Type": "text/html; charset=utf-8"
    }
    
@app.route("/dashboard")
def dashboard_page():
    html_file = BASE_DIR / "frontend" / "dashboard.html"

    if not html_file.exists():
        return "ERROR: dashboard.html file not found", 404

    return html_file.read_text(encoding="utf-8"), 200, {
        "Content-Type": "text/html; charset=utf-8"
    }
@app.route("/profile")
def profile_page():
    html_file = BASE_DIR / "frontend" / "profile.html"

    if not html_file.exists():
        return "ERROR: profile.html file not found", 404

    return html_file.read_text(encoding="utf-8"), 200, {
        "Content-Type": "text/html; charset=utf-8"
    }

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