import mysql.connector

def view_doctor():
    
    mysqldb = mysql.connector.connect(host="localhost", user="root", password="", database="hospital_db")
    mycursor = mysqldb.cursor()
    
    try:
        mycursor.execute("SELECT * FROM DOCTOR")
        result = mycursor.fetchall()
        print("\nDoctor ID | Name | Specialization | Contact | Experience")
        for i in result:
            print(i[0], "|", i[1], "|", i[2], "|", i[3], "|", i[4])
            
    except:
        print("Error! Unable to fetch doctors!")
        
    mysqldb.close()
