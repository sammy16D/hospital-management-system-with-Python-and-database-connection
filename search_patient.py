import mysql.connector

def search_patient():
    
    mysqldb = mysql.connector.connect(host="localhost", user="root", password="", database="hospital_db")
    mycursor = mysqldb.cursor()
    
    try:
        p_name = input("Enter Patient Name to search: ")
        mycursor.execute("SELECT * FROM PATIENT WHERE patient_name=%s", (p_name,))
        result = mycursor.fetchall()
        if result:
            print("\nPatient ID | Name | Age | Gender | Affected_by | Doctor ID")
            for i in result:
                print(i[0], "|", i[1], "|", i[2], "|", i[3], "|", i[4], "|", i[5])
        else:
            print("Patient not found!!")
            
    except:
        print("Error! Unable to search patient!")
        
    mysqldb.close()
