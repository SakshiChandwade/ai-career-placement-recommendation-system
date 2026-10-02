
from flask import Blueprint, jsonify
from backend.recommendation import get_career_recommendations

recommendation_bp = Blueprint(
    "recommendation",
    __name__,
    url_prefix="/api/recommendations"
)

@recommendation_bp.route("/<int:student_id>", methods=["GET"])
def recommend_careers(student_id):
    try:
        recommendations = get_career_recommendations(student_id)

        return jsonify({
            "status": "success",
            "student_id": student_id,
            "total_recommendations": len(recommendations),
            "recommendations": recommendations
        }), 200

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500