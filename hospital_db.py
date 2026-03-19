import mysql.connector

mysqldb = mysql.connector.connect(host="localhost", user="root", password="")
mycursor = mysqldb.cursor()
mycursor.execute("CREATE DATABASE hospital_db")
print("Database 'hospital_db' created successfully...")
mysqldb.close()
