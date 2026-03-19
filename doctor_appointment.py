import mysql.connector

def doctor_appointment():
    
    mysqldb = mysql.connector.connect(host="localhost", user="root", password="", database="hospital_db")
    mycursor = mysqldb.cursor()
    
    try:
        p_id = int(input("Enter Patient ID: "))
        d_id = int(input("Enter new Doctor ID to be assigned: "))
        mycursor.execute("UPDATE PATIENT SET doctor_id=%s WHERE patient_id=%s", (d_id, p_id))
        mysqldb.commit()
        print("Patient assigned to doctor successfully...")
        
    except:
        mysqldb.rollback()
        print("Error! Unable to update appointment!")
        
    mysqldb.close()
