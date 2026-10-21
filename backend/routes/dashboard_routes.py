
from flask import Blueprint, jsonify, session
from backend.database import get_db_connection

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/api/dashboard", methods=["GET"])
def get_dashboard_data():
    # Dashboard data is only available to logged-in users.
    user_id = session.get("user_id")

    if not user_id:
        return jsonify({
            "success": False,
            "message": "Please log in to view your dashboard."
        }), 401

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Resolve the logged-in student's latest profile.
        cursor.execute(
            """
            SELECT id, user_id, education, branch, university,
                   graduation_year, cgpa
            FROM student_profiles
            WHERE user_id = %s
            ORDER BY id DESC
            LIMIT 1
            """,
            (user_id,)
        )
        profile = cursor.fetchone()

        # Count skills mapped to this student's profile.
        skills_count = 0

        if profile:
            cursor.execute(
                """
                SELECT COUNT(*) AS total
                FROM student_skills
                WHERE student_id = %s
                """,
                (profile["id"],)
            )
            skills_count = cursor.fetchone()["total"]

        # Get career recommendations using the existing recommendation logic.
        career_recommendations = []

        if profile:
            cursor.execute(
                """
                SELECT id
                FROM career_roles
                ORDER BY id
                """
            )
            career_roles = cursor.fetchall()

            from backend.recommendation import get_career_recommendations

            career_recommendations = get_career_recommendations(
                profile["id"]
            )

        # Get recent job opportunities.
        cursor.execute(
            """
            SELECT id, job_title, company_name, location, job_type,
                   experience_required, salary, application_url, posted_date
            FROM jobs
            ORDER BY posted_date DESC, id DESC
            LIMIT 5
            """
        )
        jobs = cursor.fetchall()

        # Count saved jobs for this student's profile.
        saved_jobs_count = 0

        if profile:
            cursor.execute(
                """
                SELECT COUNT(*) AS total
                FROM saved_jobs
                WHERE student_id = %s
                """,
                (profile["id"],)
            )
            saved_jobs_count = cursor.fetchone()["total"]

        return jsonify({
            "success": True,
            "student": {
                "id": user_id,
                "full_name": session.get("full_name", ""),
                "email": session.get("email", "")
            },
            "profile": profile,
            "stats": {
                "skills_mapped": skills_count,
                "career_matches": len(career_recommendations),
                "saved_jobs": saved_jobs_count
            },
            "career_recommendations": career_recommendations[:5],
            "jobs": jobs
        }), 200

    except Exception:
        app_logger_message = "Dashboard data could not be loaded."
        return jsonify({
            "success": False,
            "message": app_logger_message
        }), 500

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
