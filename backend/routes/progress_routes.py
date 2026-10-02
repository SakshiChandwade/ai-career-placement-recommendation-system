from flask import Blueprint, jsonify, request
from backend.database import get_db_connection

progress_bp = Blueprint("progress", __name__)

@progress_bp.route("/api/progress", methods=["POST"])
def save_progress():
    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    required_fields = [
        "student_id",
        "career_id",
        "stage_number",
        "topic_name",
        "is_completed"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"{field} is required"}), 400

    try:
        student_id = int(data["student_id"])
        career_id = int(data["career_id"])
        stage_number = int(data["stage_number"])
        topic_name = str(data["topic_name"]).strip()
        is_completed = bool(data["is_completed"])

        if student_id <= 0 or career_id <= 0 or stage_number <= 0 or not topic_name:
            return jsonify({"error": "Invalid input values"}), 400

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute("""
                SELECT id
                FROM roadmap_progress
                WHERE student_id = %s
                  AND career_id = %s
                  AND stage_number = %s
                  AND topic_name = %s
                LIMIT 1
            """, (student_id, career_id, stage_number, topic_name))

            existing = cursor.fetchone()

            if existing:
                cursor.execute("""
                    UPDATE roadmap_progress
                    SET is_completed = %s,
                        completed_at = CASE
                            WHEN %s = 1 THEN CURRENT_TIMESTAMP
                            ELSE NULL
                        END
                    WHERE id = %s
                """, (is_completed, is_completed, existing["id"]))
            else:
                cursor.execute("""
                    INSERT INTO roadmap_progress
                    (student_id, career_id, stage_number, topic_name,
                     is_completed, completed_at)
                    VALUES (%s, %s, %s, %s, %s,
                            CASE WHEN %s = 1 THEN CURRENT_TIMESTAMP ELSE NULL END)
                """, (
                    student_id, career_id, stage_number, topic_name,
                    is_completed, is_completed
                ))

            connection.commit()

            return jsonify({
                "message": "Progress saved successfully",
                "is_completed": is_completed
            }), 200

        finally:
            cursor.close()
            connection.close()

    except ValueError:
        return jsonify({"error": "IDs and stage number must be integers"}), 400
    except Exception as e:
        return jsonify({
            "error": "Unable to save progress",
            "details": str(e)
        }), 500
@progress_bp.route("/api/progress", methods=["GET"])
def get_progress():
    student_id = request.args.get("student_id", type=int)
    career_id = request.args.get("career_id", type=int)

    if not student_id or not career_id:
        return jsonify({
            "error": "student_id and career_id are required"
        }), 400

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT stage_number, topic_name, is_completed
            FROM roadmap_progress
            WHERE student_id = %s AND career_id = %s
        """, (student_id, career_id))

        progress = cursor.fetchall()

        return jsonify({
            "student_id": student_id,
            "career_id": career_id,
            "progress": progress
        }), 200

    except Exception as e:
        return jsonify({
            "error": "Unable to fetch progress",
            "details": str(e)
        }), 500

    finally:
        cursor.close()
        connection.close()