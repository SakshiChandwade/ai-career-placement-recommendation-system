import mysql.connector


def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sakshi@MySQL2026",
        database="career_recommendation_db",
        port=3306
    )

    return connection

if __name__ == "__main__":
    try:
        connection = get_db_connection()

        if connection.is_connected():
            print("MySQL Database Connected Successfully!")

        connection.close()

    except Exception as e:
        print("Database Connection Error:", e)