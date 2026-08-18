import os
import mysql.connector

from dotenv import load_dotenv

load_dotenv()


class Database:

    def __init__(self):
        db_host = os.getenv("DB_HOST", "localhost")
        db_user = os.getenv("DB_USER", "root")
        db_password = os.getenv("DB_PASSWORD", "")
        db_name = os.getenv("DB_NAME", "patient_db")

        # Connect without selecting a database first
        self.conn = mysql.connector.connect(
            host=db_host,
            user=db_user,
            password=db_password
        )

        self.cursor = self.conn.cursor(dictionary=True)

        self.cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS `{db_name}`"
        )
        self.cursor.execute(f"USE `{db_name}`")

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS User (
                userID INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL
            )
        """)

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS Patient (
                patientID INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                DoB DATE NOT NULL,
                phone VARCHAR(20) NOT NULL,
                email VARCHAR(100)
            )
        """)

        self.conn.commit()

    def execute(self, query, params=None, commit=False):
        self.cursor.execute(query, params or ())

        if commit:
            self.conn.commit()

        return self.cursor

    def close(self):
        self.cursor.close()
        self.conn.close()    