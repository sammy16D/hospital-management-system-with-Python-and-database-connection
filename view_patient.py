import mysql.connector

def view_patient():
    
    mysqldb = mysql.connector.connect(host="localhost", user="root", password="", database="hospital_db")
    mycursor = mysqldb.cursor()
    
    try:
        mycursor.execute("SELECT * FROM PATIENT")
        result = mycursor.fetchall()
        print("\nPatient ID | Name | Age | Gender | Affected_by | Doctor ID")
        for i in result:
            print(i[0], "|", i[1], "|", i[2], "|", i[3], "|", i[4], "|", i[5])
            
    except:
        print("Error! Unable to fetch patients!")
        
    mysqldb.close()
