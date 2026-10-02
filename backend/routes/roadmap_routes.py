
from flask import Blueprint, jsonify, request
from backend.roadmap import get_learning_roadmap

roadmap_bp = Blueprint("roadmap", __name__)


@roadmap_bp.route("/api/roadmap", methods=["GET"])
def get_roadmap():
    career_name = request.args.get("career")

    if not career_name:
        return jsonify({
            "error": "Career name is required"
        }), 400

    try:
        roadmap = get_learning_roadmap(career_name)

        if not roadmap:
            return jsonify({
                "message": "No learning roadmap found",
                "career": career_name
            }), 404

        return jsonify({
            "career": career_name,
            "total_stages": len(roadmap),
            "roadmap": roadmap
        }), 200

    except Exception as e:
        return jsonify({
            "error": "Unable to fetch roadmap",
            "details": str(e)
        }), 500
        
        
@roadmap_bp.route("/api/careers", methods=["GET"])
def get_careers():
    from backend.database import get_db_connection

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT id, role_name, branch
            FROM career_roles
            ORDER BY branch, role_name
        """)

        careers = cursor.fetchall()

        return jsonify({
            "total_careers": len(careers),
            "careers": careers
        }), 200

    except Exception as e:
        return jsonify({
            "error": "Unable to fetch careers",
            "details": str(e)
        }), 500

    finally:
        cursor.close()
        connection.close()