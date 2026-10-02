
from backend.database import get_db_connection


def get_career_recommendations(student_id):
    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        # Step 1: Student ki skills fetch karo
        cursor.execute("""
            SELECT s.skill_name
            FROM student_skills ss
            JOIN skills s ON ss.skill_id = s.id
            WHERE ss.student_id = %s
        """, (student_id,))

        student_skills = {
            row[0].lower() for row in cursor.fetchall()
        }

        if not student_skills:
            return []

        # Step 2: Har career ki required skills fetch karo
        cursor.execute("""
            SELECT
                cr.id,
                cr.role_name,
                cr.branch,
                s.skill_name,
                cs.importance
            FROM career_roles cr
            JOIN career_skills cs ON cr.id = cs.career_id
            JOIN skills s ON cs.skill_id = s.id
            ORDER BY cr.id
        """)

        rows = cursor.fetchall()

        # Step 3: Career-wise matching calculate karo
        careers = {}

        weights = {
            "High": 3,
            "Medium": 2,
            "Low": 1
        }

        for career_id, role, branch, skill, importance in rows:
            if career_id not in careers:
                careers[career_id] = {
                    "career": role,
                    "branch": branch,
                    "matched": [],
                    "total_weight": 0,
                    "matched_weight": 0
                }

            weight = weights.get(importance, 1)
            careers[career_id]["total_weight"] += weight

            if skill.lower() in student_skills:
                careers[career_id]["matched"].append(skill)
                careers[career_id]["matched_weight"] += weight

        # Step 4: Score calculate karo
        recommendations = []

        for career in careers.values():
            total = career["total_weight"]
            matched = career["matched_weight"]

            score = (matched / total) * 100 if total else 0

            recommendations.append({
                "career": career["career"],
                "branch": career["branch"],
                "match_score": round(score, 2),
                "matched_skills": career["matched"]
            })

        # Highest score first
        recommendations.sort(
            key=lambda x: x["match_score"],
            reverse=True
        )

        return recommendations

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    results = get_career_recommendations(1)

    print("\nCareer Recommendations\n")

    for item in results[:5]:
        print("Career:", item["career"])
        print("Branch:", item["branch"])
        print("Match Score:", item["match_score"], "%")
        print("Matched Skills:", item["matched_skills"])
        print("-" * 40)