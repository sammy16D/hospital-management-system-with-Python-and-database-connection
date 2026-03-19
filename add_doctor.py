import mysql.connector

def add_doctor():
    mysqldb = mysql.connector.connect(host="localhost", user="root", password="", database="hospital_db")
    mycursor = mysqldb.cursor()
    
    try:
        d_id = int(input("Enter Doctor ID: "))
        d_name = input("Enter Doctor Name: ")
        spec = input("Enter Specialization: ")
        cont = input("Enter Contact: ")
        exp = int(input("Enter Experience (in years): "))
        mycursor.execute("INSERT INTO DOCTOR VALUES (%s,%s,%s,%s,%s)", (d_id, d_name, spec, cont, exp))
        mysqldb.commit()
        print("Doctor added successfully...")
        
    except:
        mysqldb.rollback()
        print("Error! Unable to add doctor!")
        
    mysqldb.close()
