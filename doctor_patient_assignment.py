import mysql.connector

def doctor_patient_assignment():
    
    mysqldb = mysql.connector.connect(host="localhost", user="root", password="", database="hospital_db")
    mycursor = mysqldb.cursor()
    
    try:
        mycursor.execute("""SELECT d.doctor_name, p.patient_name, p.affected_by, p.age 
                            FROM DOCTOR d 
                            JOIN PATIENT p ON d.doctor_id = p.doctor_id""")
        result = mycursor.fetchall()
        print("\nDoctor Name | Patient Name | Affected_by | Age")
        for i in result:
            print(i[0], "|", i[1], "|", i[2], "|", i[3])
            
    except:
        print("Error! Unable to show doctor-patient assignment!")
        
    mysqldb.close()
