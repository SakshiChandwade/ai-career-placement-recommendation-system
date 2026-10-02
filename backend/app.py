
from flask import Flask, jsonify, send_from_directory
from pathlib import Path

from backend.routes.roadmap_routes import roadmap_bp
from backend.routes.progress_routes import progress_bp
app = Flask(__name__)

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Register roadmap API
app.register_blueprint(roadmap_bp)
app.register_blueprint(progress_bp)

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
    html_file = BASE_DIR / "frontend" / "roadmap.html"

    if not html_file.exists():
        return "ERROR: roadmap.html file not found", 404

    content = html_file.read_text(encoding="utf-8")
    print("HTML file path:", html_file)
    print("HTML file size:", len(content))
    print("HTML preview:", repr(content[:200]))

    return content, 200, {"Content-Type": "text/html; charset=utf-8"}
if __name__ == "__main__":
    app.run(debug=True)