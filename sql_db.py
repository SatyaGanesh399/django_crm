import mysql.connector

dataBase = mysql.connector.connect(
    host = "localhost",
    user =  "root",
    password = ""
)

cursorObject = dataBase.cursor()    
cursorObject.execute("CREATE DATABASE IF NOT EXISTS sql_db")

dataBase.close()

print("All Done!")