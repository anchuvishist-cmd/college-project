
import mysql.connector
from config import Config

def get_db_connection():
    connection = mysql.connector.connect(
        host=Config.MYSQL_HOST,
        user=Config.MYSQL_USER,
        password=Config.MYSQL_PASSWORD,
        database=Config.MYSQL_DATABASE
    )
    return connection


if __name__ == "__main__":
    try:
        connection = get_db_connection()

        print("MYSQL DATABASE CONNECTED SUCCESSFULLY!")

        connection.close()

    except mysql.connector.Error as error:
        print("DATABASE CONNECTION FAILED!")
        print(error)
