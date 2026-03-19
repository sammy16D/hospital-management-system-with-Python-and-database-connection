import mysql.connector

def delete_patient():
    
    mysqldb = mysql.connector.connect(host="localhost", user="root", password="", database="hospital_db")
    mycursor = mysqldb.cursor()
    
    try:
        p_id = int(input("Enter Patient ID to delete: "))
        mycursor.execute("DELETE FROM PATIENT WHERE patient_id=%s", (p_id,))
        mysqldb.commit()
        print("Patient deleted successfully...")
        
    except:
        mysqldb.rollback()
        print("Error! Unable to delete patient!")
        
    mysqldb.close()
