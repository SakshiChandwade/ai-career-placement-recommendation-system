
from flask import Blueprint, jsonify, request, session, current_app
from backend.database import get_db_connection
from backend.resume import extract_text_from_pdf, analyze_resume_text 
from pathlib import Path
from werkzeug.utils import secure_filename
import uuid


resume_bp = Blueprint("resume", __name__)

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Resume upload directory
UPLOAD_FOLDER = BASE_DIR / "uploads" / "resumes"

# Maximum upload size: 10 MB
MAX_RESUME_SIZE = 10 * 1024 * 1024


@resume_bp.route("/api/resume/upload", methods=["POST"])
def upload_resume():

    # 1. Check student login
    if "user_id" not in session:
        return jsonify({
            "status": "error",
            "message": "Please log in first."
        }), 401

    # 2. Check uploaded file
    if "resume" not in request.files:
        return jsonify({
            "status": "error",
            "message": "Please select a PDF resume."
        }), 400

    file = request.files["resume"]

    if not file.filename:
        return jsonify({
            "status": "error",
            "message": "No file selected."
        }), 400

    # 3. Validate file extension
    original_name = secure_filename(file.filename)

    if not original_name or not original_name.lower().endswith(".pdf"):
        return jsonify({
            "status": "error",
            "message": "Only PDF resume files are allowed."
        }), 400

    # 4. Check file size
    if request.content_length and request.content_length > MAX_RESUME_SIZE:
        return jsonify({
            "status": "error",
            "message": "Resume file must be smaller than 10 MB."
        }), 413

    connection = None
    cursor = None
    saved_path = None

    try:
        # 5. Connect to database
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        user_id = session["user_id"]

        # 6. Get actual student profile ID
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

        profile = cursor.fetchone()

        if not profile:
            return jsonify({
                "status": "error",
                "message": "Please complete your student profile first."
            }), 400

        student_id = profile["id"]

        # 7. Create upload directory
        UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

        # Generate unique filename
        unique_filename = f"{uuid.uuid4().hex}.pdf"
        saved_path = UPLOAD_FOLDER / unique_filename

        # 8. Save uploaded PDF
        file.save(str(saved_path))

        # 9. Extract PDF text
        extracted_text = extract_text_from_pdf(saved_path)
        analysis = analyze_resume_text(extracted_text)

        # 10. Store relative file path
        relative_path = saved_path.relative_to(BASE_DIR)

        # 11. Save resume information in MySQL
        cursor.execute(
            """
            INSERT INTO resumes
            (student_id, file_name, file_path, extracted_text)
            VALUES (%s, %s, %s, %s)
            """,
            (
                student_id,
                original_name,
                str(relative_path),
                extracted_text
            )
        )

        connection.commit()

        return jsonify({
            "status": "success",
            "message": "Resume uploaded and text extracted successfully.",
            "resume_id": cursor.lastrowid,
            "file_name": original_name,
            "extracted_text": extracted_text,
            "analysis": analysis,
        }), 201

    except ValueError as error:

        if saved_path and saved_path.exists():
            saved_path.unlink()

        return jsonify({
            "status": "error",
            "message": str(error)
        }), 400

    except Exception:

        if connection and connection.is_connected():
            connection.rollback()

        if saved_path and saved_path.exists():
            saved_path.unlink()

        current_app.logger.exception("Resume upload failed")

        return jsonify({
            "status": "error",
            "message": "Unable to upload resume. Please try again."
        }), 500

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
