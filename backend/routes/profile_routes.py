
from flask import Blueprint, jsonify, request, session, current_app
from flask import Blueprint

from backend.database import get_db_connection

profile_bp = Blueprint("profile", __name__)

PROFILE_FIELDS = [
    "education",
    "branch",
    "university",
    "graduation_year",
    "cgpa",
    "projects",
    "certifications",
    "interests",
    "preferred_location",
    "preferred_job_type",
]


def get_profile_data(data):
    """Validate and prepare fields received from the profile form."""
    profile = {}

    for field in PROFILE_FIELDS:
        value = data.get(field)

        if isinstance(value, str):
            value = value.strip()
            value = value if value else None

        profile[field] = value

    year = profile["graduation_year"]
    if year is not None:
        try:
            profile["graduation_year"] = int(year)
            if not 1900 <= profile["graduation_year"] <= 2100:
                raise ValueError
        except (TypeError, ValueError):
            raise ValueError("Enter a valid graduation year.")

    cgpa = profile["cgpa"]
    if cgpa is not None:
        try:
            profile["cgpa"] = float(cgpa)
            if not 0 <= profile["cgpa"] <= 10:
                raise ValueError
        except (TypeError, ValueError):
            raise ValueError("CGPA must be between 0 and 10.")

    return profile


@profile_bp.route("/api/profile", methods=["GET"])
def get_profile():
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

        cursor.execute(
            """
            SELECT id, user_id, education, branch, university,
                   graduation_year, cgpa, projects, certifications,
                   interests, preferred_location, preferred_job_type
            FROM student_profiles
            WHERE user_id = %s
            ORDER BY id DESC
            LIMIT 1
            """,
            (session["user_id"],)
        )

        profile = cursor.fetchone()

        if profile and profile["cgpa"] is not None:
            profile["cgpa"] = float(profile["cgpa"])

        return jsonify({
            "status": "success",
            "profile": profile
        })

    except Exception:
        current_app.logger.exception("Unable to load student profile")
        return jsonify({
            "status": "error",
            "message": "Unable to load profile from database."
        }), 500

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()


@profile_bp.route("/api/profile", methods=["POST", "PUT"])
def save_profile():
    if "user_id" not in session:
        return jsonify({
            "status": "error",
            "message": "Please log in first."
        }), 401

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({
            "status": "error",
            "message": "Send profile data as JSON."
        }), 400

    try:
        profile = get_profile_data(data)
    except ValueError as error:
        return jsonify({
            "status": "error",
            "message": str(error)
        }), 400

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        user_id = session["user_id"]

        cursor.execute(
            """
            SELECT id
            FROM student_profiles
            WHERE user_id = %s
            ORDER BY id DESC
            LIMIT 1
            """,
            (user_id,)
        )
        existing = cursor.fetchone()

        if existing:
            assignments = ", ".join(
                f"{field} = %s" for field in PROFILE_FIELDS
            )
            values = [profile[field] for field in PROFILE_FIELDS]
            values.extend([existing["id"], user_id])

            cursor.execute(
                f"""
                UPDATE student_profiles
                SET {assignments}
                WHERE id = %s AND user_id = %s
                """,
                tuple(values)
            )
            message = "Profile updated successfully."

        else:
            columns = ", ".join(["user_id"] + PROFILE_FIELDS)
            placeholders = ", ".join(["%s"] * (len(PROFILE_FIELDS) + 1))
            values = [user_id] + [profile[field] for field in PROFILE_FIELDS]

            cursor.execute(
                f"""
                INSERT INTO student_profiles ({columns})
                VALUES ({placeholders})
                """,
                tuple(values)
            )
            message = "Profile saved successfully."

        connection.commit()

        return jsonify({
            "status": "success",
            "message": message
        })

    except Exception:
        if connection and connection.is_connected():
            connection.rollback()

        current_app.logger.exception("Unable to save student profile")
        return jsonify({
            "status": "error",
            "message": "Unable to save profile to database."
        }), 500

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close() 