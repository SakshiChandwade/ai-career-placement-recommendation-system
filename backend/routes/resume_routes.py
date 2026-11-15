
from flask import Blueprint, jsonify, request, session, current_app
from backend.database import get_db_connection
from backend.resume import extract_text_from_pdf, analyze_resume_text
from pathlib import Path
from werkzeug.utils import secure_filename
import uuid
import re


resume_bp = Blueprint("resume", __name__)

BASE_DIR = Path(__file__).resolve().parents[2]
UPLOAD_FOLDER = BASE_DIR / "uploads" / "resumes"

MAX_RESUME_SIZE = 10 * 1024 * 1024


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def clean_value(value):
    """Convert extracted values into safe profile values."""

    if value is None:
        return None

    if isinstance(value, str):
        value = value.strip()

        if value.lower() in ("", "not found", "n/a", "none", "null"):
            return None

    return value


def list_to_text(items):
    """Convert extracted lists into profile textarea format."""

    if not isinstance(items, list):
        return clean_value(items)

    values = []

    for item in items:
        if isinstance(item, dict):
            item = item.get("name") or item.get("title") or ""

        item = clean_value(item)

        if item:
            values.append(str(item))

    return "\n".join(values) if values else None


def prepare_profile_updates(analysis):
    """Prepare extracted resume data for student_profiles."""

    education = analysis.get("education") or {}

    if not isinstance(education, dict):
        education = {}

    updates = {
        "education": clean_value(education.get("degree")),
        "branch": clean_value(education.get("branch")),
        "graduation_year": clean_value(
            education.get("graduation_year")
        ),
        "cgpa": clean_value(education.get("cgpa")),
        "projects": None,
        "certifications": list_to_text(
            analysis.get("certifications", [])
        ),
        "interests": list_to_text(
            analysis.get("career_interests", [])
        )
    }

    # Existing database has one university field.
    institute = clean_value(education.get("institute"))
    university = clean_value(education.get("university"))

    # Remove expected graduation text from institute if present.
    if institute:
        institute = re.sub(
            r"\s*\|\s*Expected Graduation\s*:\s*\d{4}",
            "",
            str(institute),
            flags=re.IGNORECASE
        ).strip()

    university_parts = []

    if institute:
        university_parts.append(str(institute))

    if university and university != institute:
        university_parts.append(str(university))

    updates["university"] = (
        " | ".join(university_parts)
        if university_parts else None
    )

    # Format projects for the existing profile textarea.
    projects = analysis.get("projects", [])
    project_lines = []

    if isinstance(projects, list):

        for project in projects:

            if isinstance(project, dict):

                title = clean_value(project.get("title"))
                description = project.get("description")
                technologies = project.get("technologies", [])
                status = clean_value(project.get("status"))

                if isinstance(technologies, list):
                    technologies = ", ".join(
                        str(item) for item in technologies if item
                    )

                if isinstance(description, list):
                    description = "\n".join(
                        str(item) for item in description if item
                    )

                description = clean_value(description)

                parts = []

                if title:
                    parts.append(str(title))

                if technologies:
                    parts.append("Technologies: " + str(technologies))

                if status:
                    parts.append("Status: " + str(status))

                project_text = " | ".join(parts)

                if description:
                    if project_text:
                        project_text += "\n"

                    project_text += "Description: " + str(description)

                if project_text:
                    project_lines.append(project_text)

            elif isinstance(project, str) and project.strip():
                project_lines.append(project.strip())

    updates["projects"] = (
        "\n\n".join(project_lines)
        if project_lines else None
    )

    # Validate graduation year.
    if updates["graduation_year"] is not None:
        try:
            year = int(updates["graduation_year"])

            if not 1900 <= year <= 2100:
                updates["graduation_year"] = None
            else:
                updates["graduation_year"] = year

        except (TypeError, ValueError):
            updates["graduation_year"] = None

    # Validate CGPA.
    if updates["cgpa"] is not None:
        try:
            cgpa = float(updates["cgpa"])

            if not 0 <= cgpa <= 10:
                updates["cgpa"] = None
            else:
                updates["cgpa"] = cgpa

        except (TypeError, ValueError):
            updates["cgpa"] = None

    return updates


def get_current_profile(cursor, student_id, user_id):
    """Fetch the student's existing profile values."""

    cursor.execute(
        """
        SELECT
            education,
            branch,
            university,
            graduation_year,
            cgpa,
            projects,
            certifications,
            interests
        FROM student_profiles
        WHERE id = %s AND user_id = %s
        LIMIT 1
        """,
        (student_id, user_id)
    )

    return cursor.fetchone()


def update_profile_from_resume(cursor, student_id, user_id, analysis):
    """
    Update only fields containing valid extracted values.

    Missing resume information will never erase existing profile data.
    This function is called only after user confirmation.
    """

    updates = prepare_profile_updates(analysis)

    # Only accept non-empty extracted values.
    valid_updates = {
        field: value
        for field, value in updates.items()
        if value is not None
    }

    if not valid_updates:
        return 0

    allowed_fields = {
        "education",
        "branch",
        "university",
        "graduation_year",
        "cgpa",
        "projects",
        "certifications",
        "interests"
    }

    fields = [
        field for field in valid_updates
        if field in allowed_fields
    ]

    set_clause = ", ".join(
        f"{field} = %s" for field in fields
    )

    values = [valid_updates[field] for field in fields]

    values.extend([student_id, user_id])

    query = f"""
        UPDATE student_profiles
        SET {set_clause}
        WHERE id = %s AND user_id = %s
    """

    cursor.execute(query, tuple(values))

    return cursor.rowcount


# --------------------------------------------------
# API 1: UPLOAD AND ANALYZE RESUME
# --------------------------------------------------

@resume_bp.route("/api/resume/upload", methods=["POST"])
def upload_resume():

    if "user_id" not in session:
        return jsonify({
            "status": "error",
            "message": "Please log in first."
        }), 401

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

    original_name = secure_filename(file.filename)

    if not original_name or not original_name.lower().endswith(".pdf"):
        return jsonify({
            "status": "error",
            "message": "Only PDF resume files are allowed."
        }), 400

    if request.content_length and request.content_length > MAX_RESUME_SIZE:
        return jsonify({
            "status": "error",
            "message": "Resume file must be smaller than 10 MB."
        }), 413

    connection = None
    cursor = None
    saved_path = None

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

        profile = cursor.fetchone()

        if not profile:
            return jsonify({
                "status": "error",
                "message": "Please complete your student profile first."
            }), 400

        student_id = profile["id"]

        # Get existing profile before upload.
        existing_profile = get_current_profile(
            cursor,
            student_id,
            user_id
        )

        if not existing_profile:
            return jsonify({
                "status": "error",
                "message": "Student profile not found."
            }), 404

        UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

        unique_filename = f"{uuid.uuid4().hex}.pdf"
        saved_path = UPLOAD_FOLDER / unique_filename

        file.save(str(saved_path))

        # Extract PDF text and analyze resume.
        extracted_text = extract_text_from_pdf(saved_path)
        analysis = analyze_resume_text(extracted_text)

        # Prepare preview only. Do not update profile here.
        proposed_updates = prepare_profile_updates(analysis)

        relative_path = saved_path.relative_to(BASE_DIR)

        # Save uploaded resume in resumes table.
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

        resume_id = cursor.lastrowid

        # Commit only the resume record.
        connection.commit()

        return jsonify({
            "status": "success",
            "message": (
                "Resume analyzed successfully. "
                "Please review the extracted profile changes."
            ),
            "resume_id": resume_id,
            "file_name": original_name,
            "extracted_text": extracted_text,
            "analysis": analysis,
            "existing_profile": existing_profile,
            "proposed_profile": proposed_updates,
            "profile_updated": False,
            "requires_confirmation": True
        }), 201

    except ValueError as error:

        if connection and connection.is_connected():
            connection.rollback()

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


# --------------------------------------------------
# API 2: CONFIRM PROFILE UPDATE
# --------------------------------------------------

@resume_bp.route(
    "/api/resume/<int:resume_id>/confirm",
    methods=["POST"]
)
def confirm_resume_update(resume_id):
    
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

        user_id = session["user_id"]

        # Find the logged-in student's profile.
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
                "message": "Student profile not found."
            }), 404

        student_id = profile["id"]

        # Verify resume ownership before using extracted text.
        cursor.execute(
            """
            SELECT id, extracted_text, file_name
            FROM resumes
            WHERE id = %s AND student_id = %s
            LIMIT 1
            """,
            (resume_id, student_id)
        )

        resume = cursor.fetchone()

        if not resume:
            return jsonify({
                "status": "error",
                "message": "Resume not found or access denied."
            }), 404

        if not resume.get("extracted_text"):
            return jsonify({
                "status": "error",
                "message": "No extracted resume text is available."
            }), 400

        # Re-analyze saved server-side text.
        # Never trust profile values sent by the browser.
        analysis = analyze_resume_text(resume["extracted_text"])

        # Update only after explicit confirmation.
        updated_count = update_profile_from_resume(
            cursor,
            student_id,
            user_id,
            analysis
        )

        connection.commit()

        # Return the latest saved profile.
        updated_profile = get_current_profile(
            cursor,
            student_id,
            user_id
        )

        return jsonify({
            "status": "success",
            "message": "Your profile has been updated successfully.",
            "resume_id": resume_id,
            "file_name": resume["file_name"],
            "updated_fields_count": updated_count,
            "profile_updated": True,
            "profile": updated_profile
        }), 200

    except ValueError as error:

        if connection and connection.is_connected():
            connection.rollback()

        return jsonify({
            "status": "error",
            "message": str(error)
        }), 400

    except Exception:

        if connection and connection.is_connected():
            connection.rollback()

        current_app.logger.exception(
            "Resume profile confirmation failed"
        )

        return jsonify({
            "status": "error",
            "message": "Unable to update profile. Please try again."
        }), 500

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
