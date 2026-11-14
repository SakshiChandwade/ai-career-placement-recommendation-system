
from flask import Blueprint, request, jsonify, session
from backend.database import get_db_connection

job_bp = Blueprint("job", __name__)


# ============================================================
# GET ALL JOBS
# ============================================================

@job_bp.route("/api/jobs", methods=["GET"])
def get_jobs():

    if "user_id" not in session:
        return jsonify({
            "success": False,
            "message": "Please login first"
        }), 401

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        search = request.args.get("search", "").strip()
        job_type = request.args.get("job_type", "").strip()
        location = request.args.get("location", "").strip()

        query = """
            SELECT
                id,
                job_title,
                company_name,
                location,
                job_type,
                experience_required,
                salary,
                description,
                application_url,
                posted_date
            FROM jobs
            WHERE 1=1
        """

        params = []

        if search:
            query += """
                AND (
                    job_title LIKE %s
                    OR company_name LIKE %s
                    OR description LIKE %s
                )
            """
            search_value = f"%{search}%"
            params.extend([search_value, search_value, search_value])

        if job_type:
            query += " AND job_type = %s"
            params.append(job_type)

        if location:
            query += " AND location LIKE %s"
            params.append(f"%{location}%")

        query += " ORDER BY posted_date DESC, id DESC"

        cursor.execute(query, tuple(params))
        jobs = cursor.fetchall()

        return jsonify({
            "success": True,
            "total_jobs": len(jobs),
            "jobs": jobs
        }), 200

    except Exception as e:
        return jsonify({
            "success": False,
            "message": "Unable to fetch jobs",
            "error": str(e)
        }), 500

    finally:
        if cursor:
            cursor.close()

        if connection:
            connection.close()


# ============================================================
# SAVE JOB
# ============================================================

@job_bp.route("/api/jobs/save", methods=["POST"])
def save_job():

    # 1. LOGIN AUTHENTICATION

    if "user_id" not in session:
        return jsonify({
            "success": False,
            "message": "Please login first"
        }), 401

    connection = None
    cursor = None

    try:

        # 2. GET JOB ID

        data = request.get_json(silent=True) or {}

        job_id = data.get("job_id")

        if job_id is None:
            job_id = request.form.get("job_id")

        try:
            job_id = int(job_id)

            if job_id <= 0:
                raise ValueError

        except (TypeError, ValueError):
            return jsonify({
                "success": False,
                "message": "Valid job_id is required"
            }), 400

        # 3. DATABASE CONNECTION

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # 4. RESOLVE STUDENT PROFILE ID

        cursor.execute("""
            SELECT id
            FROM student_profiles
            WHERE user_id = %s
            LIMIT 1
        """, (session["user_id"],))

        student = cursor.fetchone()

        if not student:
            return jsonify({
                "success": False,
                "message": "Student profile not found"
            }), 404

        student_id = student["id"]

        # 5. CHECK WHETHER JOB EXISTS

        cursor.execute("""
            SELECT id
            FROM jobs
            WHERE id = %s
        """, (job_id,))

        job = cursor.fetchone()

        if not job:
            return jsonify({
                "success": False,
                "message": "Job not found"
            }), 404

        # 6. CHECK DUPLICATE SAVED JOB

        cursor.execute("""
            SELECT id
            FROM saved_jobs
            WHERE student_id = %s
            AND job_id = %s
        """, (student_id, job_id))

        existing_job = cursor.fetchone()

        if existing_job:
            return jsonify({
                "success": True,
                "message": "Job already saved",
                "already_saved": True
            }), 200

        # 7. SAVE JOB

        cursor.execute("""
            INSERT INTO saved_jobs
            (student_id, job_id)
            VALUES (%s, %s)
        """, (student_id, job_id))

        connection.commit()

        return jsonify({
            "success": True,
            "message": "Job saved successfully",
            "already_saved": False
        }), 201

    except Exception as e:

        if connection:
            connection.rollback()

        return jsonify({
            "success": False,
            "message": "Unable to save job",
            "error": str(e)
        }), 500

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()

# ============================================================
# GET MY SAVED JOBS
# ============================================================

@job_bp.route("/api/my-jobs", methods=["GET"])
def get_my_jobs():

    # 1. LOGIN AUTHENTICATION

    if "user_id" not in session:
        return jsonify({
            "success": False,
            "message": "Please login first"
        }), 401

    connection = None
    cursor = None

    try:

        # 2. DATABASE CONNECTION

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # 3. GET STUDENT PROFILE ID

        cursor.execute("""
            SELECT id
            FROM student_profiles
            WHERE user_id = %s
            LIMIT 1
        """, (session["user_id"],))

        student = cursor.fetchone()

        if not student:
            return jsonify({
                "success": False,
                "message": "Student profile not found"
            }), 404

        student_id = student["id"]

        # 4. FETCH STUDENT SAVED JOBS

        cursor.execute("""
            SELECT
                j.id,
                j.job_title,
                j.company_name,
                j.location,
                j.job_type,
                j.experience_required,
                j.salary,
                j.description,
                j.application_url,
                j.posted_date,
                sj.saved_at
            FROM saved_jobs sj
            INNER JOIN jobs j
                ON sj.job_id = j.id
            WHERE sj.student_id = %s
            ORDER BY sj.saved_at DESC
        """, (student_id,))

        jobs = cursor.fetchall()

        # 5. RETURN RESPONSE

        return jsonify({
            "success": True,
            "total_saved_jobs": len(jobs),
            "jobs": jobs
        }), 200

    except Exception as e:

        return jsonify({
            "success": False,
            "message": "Unable to fetch saved jobs",
            "error": str(e)
        }), 500

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()

# ============================================================
# REMOVE SAVED JOB
# ============================================================

@job_bp.route("/api/my-jobs/<int:job_id>", methods=["DELETE"])
def remove_saved_job(job_id):

    # 1. LOGIN AUTHENTICATION

    if "user_id" not in session:
        return jsonify({
            "success": False,
            "message": "Please login first"
        }), 401

    if job_id <= 0:
        return jsonify({
            "success": False,
            "message": "Invalid job ID"
        }), 400

    connection = None
    cursor = None

    try:

        # 2. DATABASE CONNECTION

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # 3. RESOLVE STUDENT PROFILE ID

        cursor.execute("""
            SELECT id
            FROM student_profiles
            WHERE user_id = %s
            LIMIT 1
        """, (session["user_id"],))

        student = cursor.fetchone()

        if not student:
            return jsonify({
                "success": False,
                "message": "Student profile not found"
            }), 404

        student_id = student["id"]

        # 4. VERIFY JOB OWNERSHIP

        cursor.execute("""
            SELECT id
            FROM saved_jobs
            WHERE student_id = %s
            AND job_id = %s
        """, (student_id, job_id))

        saved_job = cursor.fetchone()

        if not saved_job:
            return jsonify({
                "success": False,
                "message": "Saved job not found"
            }), 404

        # 5. DELETE ONLY CURRENT STUDENT'S JOB

        cursor.execute("""
            DELETE FROM saved_jobs
            WHERE student_id = %s
            AND job_id = %s
        """, (student_id, job_id))

        connection.commit()

        return jsonify({
            "success": True,
            "message": "Saved job removed successfully"
        }), 200

    except Exception as e:

        if connection:
            connection.rollback()

        return jsonify({
            "success": False,
            "message": "Unable to remove saved job",
            "error": str(e)
        }), 500

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()

# ============================================================
# SMART JOB & INTERNSHIP RECOMMENDATIONS
# ============================================================

@job_bp.route("/api/jobs/recommended", methods=["GET"])
def get_recommended_jobs():

    # 1. LOGIN AUTHENTICATION

    if "user_id" not in session:
        return jsonify({
            "success": False,
            "message": "Please login first"
        }), 401

    connection = None
    cursor = None

    try:

        # 2. DATABASE CONNECTION

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # 3. GET STUDENT PROFILE ID

        cursor.execute("""
            SELECT id
            FROM student_profiles
            WHERE user_id = %s
            LIMIT 1
        """, (session["user_id"],))

        student = cursor.fetchone()

        if not student:
            return jsonify({
                "success": False,
                "message": "Student profile not found"
            }), 404

        student_id = student["id"]

        # 4. FETCH JOBS AND MATCH STUDENT SKILLS

        cursor.execute("""
            SELECT
                j.id AS job_id,
                j.job_title,
                j.company_name,
                j.location,
                j.job_type,
                j.experience_required,
                j.salary,
                j.description,
                j.application_url,
                j.posted_date,

                js.skill_id,
                s.skill_name,
                COALESCE(js.importance, 'Medium') AS importance,

                ss.proficiency_level

            FROM jobs j

            LEFT JOIN job_skills js
                ON j.id = js.job_id

            LEFT JOIN skills s
                ON js.skill_id = s.id

            LEFT JOIN student_skills ss
                ON ss.skill_id = js.skill_id
                AND ss.student_id = %s

            ORDER BY j.posted_date DESC, j.id DESC

        """, (student_id,))

        rows = cursor.fetchall()

        # 5. IMPORTANCE WEIGHT

        importance_weights = {
            "High": 3,
            "Medium": 2,
            "Low": 1
        }

        recommendations = {}

        # 6. PROCESS EACH JOB

        for row in rows:

            job_id = row["job_id"]

            if job_id not in recommendations:

                recommendations[job_id] = {
                    "id": job_id,
                    "job_title": row["job_title"],
                    "company_name": row["company_name"],
                    "location": row["location"],
                    "job_type": row["job_type"],
                    "experience_required": row["experience_required"],
                    "salary": row["salary"],
                    "description": row["description"],
                    "application_url": row["application_url"],
                    "posted_date": row["posted_date"],

                    "matched_skills": [],
                    "missing_skills": [],
                    "total_required_skills": 0,
                    "matched_skills_count": 0,
                    "total_weight": 0,
                    "matched_weight": 0
                }

            job = recommendations[job_id]

            # Jobs without mapped skills
            if row["skill_id"] is None:
                continue

            skill_weight = importance_weights.get(
                row["importance"], 2
            )

            job["total_required_skills"] += 1
            job["total_weight"] += skill_weight

            skill_data = {
                "skill_id": row["skill_id"],
                "skill_name": row["skill_name"],
                "importance": row["importance"]
            }

            # 7. MATCH STUDENT SKILLS

            if row["proficiency_level"] is not None:

                skill_data["proficiency_level"] = (
                    row["proficiency_level"]
                )

                job["matched_skills"].append(skill_data)

                job["matched_skills_count"] += 1
                job["matched_weight"] += skill_weight

            else:

                job["missing_skills"].append(skill_data)

        # 8. CALCULATE MATCH PERCENTAGE

        for job in recommendations.values():

            if job["total_weight"] > 0:

                match_percentage = (
                    job["matched_weight"] /
                    job["total_weight"]
                ) * 100

            else:
                match_percentage = 0

            job["match_percentage"] = round(
                match_percentage, 2
            )

            job["missing_skills_count"] = len(
                job["missing_skills"]
            )

            # Remove internal calculation fields

            del job["total_weight"]
            del job["matched_weight"]

        # 9. SORT BY MATCH PERCENTAGE

        recommended_jobs = sorted(
            recommendations.values(),
            key=lambda x: (
                x["match_percentage"],
                x["matched_skills_count"]
            ),
            reverse=True
        )

        # 10. RETURN RESPONSE

        return jsonify({
            "success": True,
            "student_id": student_id,
            "total_recommendations": len(recommended_jobs),
            "jobs": recommended_jobs
        }), 200

    except Exception as e:

        return jsonify({
            "success": False,
            "message": "Unable to generate job recommendations",
            "error": str(e)
        }), 500

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()
