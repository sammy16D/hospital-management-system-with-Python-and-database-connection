import mysql.connector

mysqldb = mysql.connector.connect(host="localhost", user="root", password="", database="hospital_db")
mycursor = mysqldb.cursor()

mycursor.execute("""CREATE TABLE DOCTOR (
    doctor_id INT PRIMARY KEY,
    doctor_name VARCHAR(100),
    specialization VARCHAR(50),
    contact VARCHAR(15),
    experience INT
)""")

mycursor.execute("""CREATE TABLE PATIENT (
    patient_id INT PRIMARY KEY,
    patient_name VARCHAR(100),
    age INT,
    gender VARCHAR(10),
    affected_by VARCHAR(100),
    doctor_id INT
)""")

print("Tables DOCTOR and PATIENT created successfully...")
mysqldb.close()
