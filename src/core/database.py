import pymysql

def connect_to_db():
    connection = pymysql.connect(
        host="localhost",
        user="root",
        password="",
        database="book_keeping"
    )
    return connection