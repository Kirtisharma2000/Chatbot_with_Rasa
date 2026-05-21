import mysql.connector

def get_connection():
    try:
        connection = mysql.connector.connect(
            host="127.0.0.1",
            port=3306,
            user="root",
            password="root123",
            database="hospital_db"
        )
        return connection

    except mysql.connector.Error as err:
        print(f"Error: {err}")
        return None


