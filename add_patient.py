import mysql.connector

def add_patient():
    
    mysqldb = mysql.connector.connect(host="localhost", user="root", password="", database="hospital_db")
    mycursor = mysqldb.cursor()
    
    try:
        p_id = int(input("Enter Patient ID: "))
        p_name = input("Enter Patient Name: ")
        age = int(input("Enter Age: "))
        gender = input("Enter Gender (Male/Female): ")
        disease = input("Enter Disease: ")
        d_id = int(input("Enter Doctor ID to be assigned: "))
        mycursor.execute("INSERT INTO PATIENT VALUES (%s,%s,%s,%s,%s,%s)", (p_id, p_name, age, gender, disease, d_id))
        mysqldb.commit()
        print("Patient added successfully...")
        
    except:
        mysqldb.rollback()
        print("Error! Unable to add patient!")
        
    mysqldb.close()
