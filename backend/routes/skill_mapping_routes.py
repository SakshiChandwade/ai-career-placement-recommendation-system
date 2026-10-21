
from flask import Blueprint, jsonify, request, session, current_app

from backend.database import get_db_connection

skill_mapping_bp = Blueprint(
    "skill_mapping",
    __name__,
    url_prefix="/api/skill-mapping"
)


@skill_mapping_bp.route("/roles", methods=["GET"])
def get_career_roles():
    """Return available career roles."""
    if "user_id" not in session:
        return jsonify({
            "status": "error",
            "message": "Please log in first."
        }), 401

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, role_name, branch, description
            FROM career_roles
            ORDER BY role_name
        """)

        roles = cursor.fetchall()

        return jsonify({
            "status": "success",
            "roles": roles
        }), 200

    except Exception:
        current_app.logger.exception("Unable to fetch career roles")
        return jsonify({
            "status": "error",
            "message": "Unable to load career roles."
        }), 500

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


@skill_mapping_bp.route("/analyze", methods=["GET"])
def analyze_skill_mapping():
    """Compare the logged-in student's skills with a selected career."""
    if "user_id" not in session:
        return jsonify({
            "status": "error",
            "message": "Please log in first."
        }), 401

    role_id = request.args.get("role_id", type=int)

    if not role_id or role_id < 1:
        return jsonify({
            "status": "error",
            "message": "Please provide a valid role_id."
        }), 400

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Resolve the logged-in user's student profile.
        cursor.execute("""
            SELECT id
            FROM student_profiles
            WHERE user_id = %s
            ORDER BY id DESC
            LIMIT 1
        """, (session["user_id"],))

        profile = cursor.fetchone()

        if not profile:
            return jsonify({
                "status": "error",
                "message": "Student profile not found. Please complete your profile."
            }), 404

        profile_id = profile["id"]

        # Fetch the selected career role.
        cursor.execute("""
            SELECT id, role_name, branch, description
            FROM career_roles
            WHERE id = %s
        """, (role_id,))

        role = cursor.fetchone()

        if not role:
            return jsonify({
                "status": "error",
                "message": "Selected career role was not found."
            }), 404

        # Fetch the student's saved skills.
        cursor.execute("""
            SELECT s.id, s.skill_name, s.category,
                   ss.proficiency_level
            FROM student_skills ss
            JOIN skills s ON s.id = ss.skill_id
            WHERE ss.student_id = %s
            ORDER BY s.skill_name
        """, (profile_id,))

        student_rows = cursor.fetchall()

        # Fetch skills required by the selected career.
        cursor.execute("""
            SELECT s.id, s.skill_name, s.category,
                   cs.importance
            FROM career_skills cs
            JOIN skills s ON s.id = cs.skill_id
            WHERE cs.career_id = %s
            ORDER BY s.skill_name
        """, (role_id,))

        required_rows = cursor.fetchall()

        if not required_rows:
            return jsonify({
                "status": "success",
                "role": role,
                "message": "No required skills are mapped to this career yet.",
                "student_skills": student_rows,
                "matched_skills": [],
                "missing_skills": [],
                "match_percentage": 0
            }), 200

        student_skill_ids = {
            item["id"] for item in student_rows
        }

        weights = {
            "High": 3,
            "Medium": 2,
            "Low": 1
        }

        matched_skills = []
        missing_skills = []
        total_weight = 0
        matched_weight = 0

        for item in required_rows:
            weight = weights.get(item["importance"], 1)
            total_weight += weight

            if item["id"] in student_skill_ids:
                matched_skills.append(item)
                matched_weight += weight
            else:
                missing_skills.append(item)

        match_percentage = round(
            (matched_weight / total_weight) * 100, 2
        ) if total_weight else 0

        return jsonify({
            "status": "success",
            "role": role,
            "student_skills": student_rows,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "match_percentage": match_percentage,
            "total_required_skills": len(required_rows),
            "matched_count": len(matched_skills),
            "missing_count": len(missing_skills)
        }), 200

    except Exception:
        current_app.logger.exception("Unable to analyze skill mapping")
        return jsonify({
            "status": "error",
            "message": "Unable to analyze skills. Please try again."
        }), 500

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
