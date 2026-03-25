import mysql.connector

def insert_result(name, score, status):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="resume_ai"
    )

    cursor = conn.cursor()
    query = "INSERT INTO results (resume_name, score, status) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, score, status))

    conn.commit()
    conn.close()