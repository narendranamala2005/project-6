import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='Narendra1452',
        database='logaudit_db1'
    )