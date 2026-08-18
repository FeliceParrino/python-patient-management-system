import bcrypt
import mysql.connector


class User:

    def __init__(self, db):
        self.db = db

    def register(self, username, password):
        existing_user = self.db.execute(
            "SELECT userID FROM User WHERE username = %s",
            (username,)
        ).fetchone()

        if existing_user:
            print("\n [!] Username already in use. Try another one.")
            return False

        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

        try:
            self.db.execute(
                "INSERT INTO User (username, password) VALUES (%s, %s)",
                (username, hashed_password),
                commit=True
            )

            print("\n [+] User registered successfully!")
            return True

        except mysql.connector.Error as error:
            print(f"\n [!] Registration error: {error}")
            return False

    def login(self, username, password):
        user = self.db.execute(
            "SELECT password FROM User WHERE username = %s",
            (username,)
        ).fetchone()

        if not user:
            return False

        return bcrypt.checkpw(
            password.encode("utf-8"),
            user["password"].encode("utf-8")
        )