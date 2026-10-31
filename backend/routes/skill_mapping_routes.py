
from flask import Blueprint, jsonify, request, session, current_app

from backend.database import get_db_connection

skill_mapping_bp = Blueprint(
    "skill_mapping",
    __name__,
    url_prefix="/api/skill-mapping"
)


@skill_mapping_bp.route("/available-skills", methods=["GET"])
def get_available_skills():
    """Return the available skills from the master skills table."""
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
            SELECT id, skill_name, category
            FROM skills
            ORDER BY skill_name
        """)

        skills = cursor.fetchall()

        return jsonify({
            "status": "success",
            "skills": skills
        }), 200

    except Exception:
        current_app.logger.exception("Unable to fetch available skills")
        return jsonify({
            "status": "error",
            "message": "Unable to load available skills."
        }), 500

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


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

@skill_mapping_bp.route("/skills", methods=["POST"])
def save_student_skills():
    """Save or update skills for the logged-in student."""
    if "user_id" not in session:
        return jsonify({
            "status": "error",
            "message": "Please log in first."
        }), 401

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Send skill data as JSON."
        }), 400

    skills_data = data.get("skills")

    if not isinstance(skills_data, list) or not skills_data:
        return jsonify({
            "status": "error",
            "message": "Provide at least one skill."
        }), 400

    valid_levels = {
        "Beginner", "Intermediate", "Advanced", "Expert"
    }

    for item in skills_data:
        if not isinstance(item, dict):
            return jsonify({
                "status": "error",
                "message": "Each skill must be an object."
            }), 400

        skill_id = item.get("skill_id")
        level = item.get("proficiency_level")

        if (
            isinstance(skill_id, bool)
            or not isinstance(skill_id, int)
            or skill_id < 1
        ):
            return jsonify({
                "status": "error",
                "message": "Each skill must have a valid skill_id."
            }), 400

        if level not in valid_levels:
            return jsonify({
                "status": "error",
                "message": "Invalid proficiency level."
            }), 400

    skill_ids = [item["skill_id"] for item in skills_data]

    if len(skill_ids) != len(set(skill_ids)):
        return jsonify({
            "status": "error",
            "message": "Duplicate skills are not allowed."
        }), 400

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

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
                "message": "Please complete your profile first."
            }), 404

        profile_id = profile["id"]

        placeholders = ", ".join(["%s"] * len(skill_ids))
        cursor.execute(
            f"SELECT id FROM skills WHERE id IN ({placeholders})",
            tuple(skill_ids)
        )

        existing_ids = {row["id"] for row in cursor.fetchall()}

        if existing_ids != set(skill_ids):
            return jsonify({
                "status": "error",
                "message": "One or more selected skills do not exist."
            }), 400

        for item in skills_data:
            cursor.execute("""
                SELECT id
                FROM student_skills
                WHERE student_id = %s AND skill_id = %s
                LIMIT 1
            """, (profile_id, item["skill_id"]))

            existing_skill = cursor.fetchone()

            if existing_skill:
                cursor.execute("""
                    UPDATE student_skills
                    SET proficiency_level = %s
                    WHERE id = %s AND student_id = %s
                """, (
                    item["proficiency_level"],
                    existing_skill["id"],
                    profile_id
                ))
            else:
                cursor.execute("""
                    INSERT INTO student_skills
                        (student_id, skill_id, proficiency_level)
                    VALUES (%s, %s, %s)
                """, (
                    profile_id,
                    item["skill_id"],
                    item["proficiency_level"]
                ))

        connection.commit()

        return jsonify({
            "status": "success",
            "message": "Student skills saved successfully."
        }), 200

    except Exception:
        if connection and connection.is_connected():
            connection.rollback()

        current_app.logger.exception("Unable to save student skills")

        return jsonify({
            "status": "error",
            "message": "Unable to save skills. Please try again."
        }), 500

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()

@skill_mapping_bp.route("/skills/<int:skill_id>", methods=["DELETE"])
def delete_student_skill(skill_id):
    """Delete one saved skill belonging to the logged-in student."""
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
                "message": "Please complete your profile first."
            }), 404

        profile_id = profile["id"]

        cursor.execute("""
            DELETE FROM student_skills
            WHERE student_id = %s AND skill_id = %s
        """, (profile_id, skill_id))

        if cursor.rowcount == 0:
            connection.rollback()
            return jsonify({
                "status": "error",
                "message": "This saved skill was not found."
            }), 404

        connection.commit()

        return jsonify({
            "status": "success",
            "message": "Saved skill deleted successfully."
        }), 200

    except Exception:
        if connection and connection.is_connected():
            connection.rollback()

        current_app.logger.exception(
            "Unable to delete saved student skill"
        )

        return jsonify({
            "status": "error",
            "message": "Unable to delete skill. Please try again."
        }), 500

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
