
from backend.database import get_db_connection


def get_learning_roadmap(career_name):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                lr.stage_number,
                lr.stage_title,
                lr.topic_name,
                s.skill_name,
                lr.prerequisite,
                lr.project_idea,
                lr.resource_url
            FROM learning_roadmaps lr
            JOIN career_roles cr
                ON lr.career_id = cr.id
            LEFT JOIN skills s
                ON lr.skill_id = s.id
            WHERE cr.role_name = %s
            ORDER BY lr.stage_number
        """

        cursor.execute(query, (career_name,))
        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    roadmap = get_learning_roadmap("Machine Learning Engineer")

    print("\nMachine Learning Engineer Roadmap\n")

    if not roadmap:
        print("No roadmap found.")

    for stage in roadmap:
        print(f"Stage {stage['stage_number']}: {stage['stage_title']}")
        print("Topic:", stage["topic_name"])
        print("Skill:", stage["skill_name"])
        print("Prerequisite:", stage["prerequisite"])
        print("Project:", stage["project_idea"])
        print("-" * 50)