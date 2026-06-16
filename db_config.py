import mysql.connector as myconn

def connect():
    return myconn.connect(
        host = "localhost",
        user = "root",
        password = "Aastha@123",
        database = "bank_system"
    )