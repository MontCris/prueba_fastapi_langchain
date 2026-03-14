import psycopg
from app.core.config import settings

class Database:
    def __init__(self, settings):
        self.settings = settings

    def connect(self):
        try:
            connection = psycopg.connect(
                host=self.settings.database_host,
                port=self.settings.database_port,
                dbname=self.settings.database_name,
                user=self.settings.database_user,
                password=self.settings.database_password
            )
            return connection
        except Exception as e:
            print(f"Error connecting to the database: {e}")
            raise

