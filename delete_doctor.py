import mysql.connector

def delete_doctor():
    
    mysqldb = mysql.connector.connect(host="localhost", user="root", password="", database="hospital_db")
    mycursor = mysqldb.cursor()
    
    try:
        d_id = int(input("Enter Doctor ID to delete: "))
        mycursor.execute("DELETE FROM DOCTOR WHERE doctor_id=%s", (d_id,))
        mysqldb.commit()
        print("Doctor deleted successfully...")
        
    except:
        mysqldb.rollback()
        print("Error! Unable to delete doctor!")
        
    mysqldb.close()
