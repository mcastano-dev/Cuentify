import pyodbc

from config.settings import DATABASE_CONNECTION_STRING

class Database:
    def __init__(self):
        self.connection_string = DATABASE_CONNECTION_STRING

    def get_connection(self):
        return pyodbc.connect(self.connection_string)

    def execute_query(self, query, params=None):
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(query, params or ())
            results = cursor.fetchall()
            return results
        finally:
            conn.close()

    def execute_non_query(self, query, params=None):
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(query, params or ())
            conn.commit()
        finally:
            conn.close()

    def execute_transaction(self, queries):
        conn = self.get_connection()
        try:
            cursor = conn.cursor()
            for query, params in queries:
                cursor.execute(query, params or ())
            conn.commit()
        except:
            conn.rollback()
            raise
        finally:
            conn.close()