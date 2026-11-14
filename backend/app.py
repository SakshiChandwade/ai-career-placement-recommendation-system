from flask import Flask, jsonify, send_from_directory, session, redirect
from backend.routes.profile_routes import profile_bp
from pathlib import Path
from backend.routes.dashboard_routes import dashboard_bp

from backend.routes.roadmap_routes import roadmap_bp
from backend.routes.progress_routes import progress_bp
from backend.routes.recommendation_routes import recommendation_bp
from backend.routes.auth_routes import auth_bp
from backend.routes.skill_mapping_routes import skill_mapping_bp
from backend.routes.job_routes import job_bp
from backend.routes.resume_routes import resume_bp

# ============================================================
# FLASK APP
# ============================================================

app = Flask(__name__)

# Secret key for Flask session
app.secret_key = "career_recommendation_secret_key"


# ============================================================
# PROJECT DIRECTORIES
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"


# ============================================================
# REGISTER BLUEPRINTS
# ============================================================

app.register_blueprint(roadmap_bp)
app.register_blueprint(progress_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(recommendation_bp)
app.register_blueprint(profile_bp)
app.register_blueprint(skill_mapping_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(job_bp)
app.register_blueprint(resume_bp)

# ============================================================
# HOME
# ============================================================

@app.route("/")
def home():
    return jsonify({
        "message": "Career Recommendation System API is running!"
    })


# ============================================================
# API TEST
# ============================================================

@app.route("/api/test")
def test_api():
    return jsonify({
        "status": "success",
        "message": "Backend API is working!"
    })


# ============================================================
# REGISTER PAGE
# ============================================================

@app.route("/register")
def register_page():

    html_file = FRONTEND_DIR / "register.html"

    if not html_file.exists():
        return "ERROR: register.html file not found", 404

    return html_file.read_text(encoding="utf-8"), 200, {
        "Content-Type": "text/html; charset=utf-8"
    }


# ============================================================
# LOGIN PAGE
# ============================================================

@app.route("/login")
def login_page():

    html_file = FRONTEND_DIR / "login.html"

    if not html_file.exists():
        return "ERROR: login.html file not found", 404

    return html_file.read_text(encoding="utf-8"), 200, {
        "Content-Type": "text/html; charset=utf-8"
    }


# ============================================================
# DASHBOARD PAGE
# ============================================================

@app.route("/dashboard")
def dashboard_page():

    # User must be logged in
    if "user_id" not in session:
        return redirect("/login")

    html_file = FRONTEND_DIR / "dashboard.html"

    if not html_file.exists():
        return "ERROR: dashboard.html file not found", 404

    return html_file.read_text(encoding="utf-8"), 200, {
        "Content-Type": "text/html; charset=utf-8"
    }


# ============================================================
# PROFILE PAGE
# ============================================================

@app.route("/profile")
def profile_page():

    # User must be logged in
    if "user_id" not in session:
        return redirect("/login")

    return send_page("profile.html")


# ============================================================
# ROADMAP PAGE
# ============================================================

@app.route("/roadmap")
def roadmap_page():

    # User must be logged in
    if "user_id" not in session:
        return redirect("/login")

    return send_page("roadmap.html")


# ============================================================
# CAREER AI PAGE
# ============================================================

@app.route("/career-ai")
def career_ai_page():

    # User must be logged in
    if "user_id" not in session:
        return redirect("/login")

    return send_page("career_ai.html")


# ============================================================
# SKILL MAPPING PAGE
# ============================================================

@app.route("/skill-mapping")
def skill_mapping_page():

    # User must be logged in
    if "user_id" not in session:
        return redirect("/login")

    return send_page("skill_mapping.html")


# ============================================================
# JOBS PAGE
# ============================================================

@app.route("/jobs")
def jobs_page():

    # User must be logged in
    if "user_id" not in session:
        return redirect("/login")

    return send_page("jobs.html")


# ============================================================
# MY JOBS PAGE
# ============================================================

@app.route("/my-jobs")
def my_jobs_page():

    # User must be logged in
    if "user_id" not in session:
        return redirect("/login")

    return send_page("my_jobs.html")

# ============================================================
# RESUME ANALYZER PAGE
# ============================================================

@app.route("/resume")
def resume_analyzer_page():

    if "user_id" not in session:
        return redirect("/login")

    return send_page("resume_analyzer.html")
# ============================================================
# LOGOUT
# ============================================================

@app.route("/logout")
def logout():

    # Remove all session data
    session.clear()

    # Redirect user to login page
    return redirect("/login")


# ============================================================
# SEND FRONTEND PAGE
# ============================================================

def send_page(filename):

    file_path = FRONTEND_DIR / filename

    if not file_path.exists():
        return jsonify({
            "status": "error",
            "message": f"{filename} file not found"
        }), 404

    return send_from_directory(FRONTEND_DIR, filename)


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":
    app.run(debug=True)