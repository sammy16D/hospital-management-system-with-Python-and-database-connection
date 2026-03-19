import mysql.connector

def search_doctor():
    mysqldb = mysql.connector.connect(host="localhost", user="root", password="", database="hospital_db")
    mycursor = mysqldb.cursor()
    
    try:
        d_name = input("Enter Doctor Name to search: ")
        mycursor.execute("SELECT * FROM DOCTOR WHERE doctor_name=%s", (d_name,))
        result = mycursor.fetchall()
        if result:
            print("\nDoctor ID | Name | Specialization | Contact | Experience")
            for i in result:
                print(i[0], "|", i[1], "|", i[2], "|", i[3], "|", i[4])
        else:
            print("Doctor not found!!")
            
    except:
        print("Error! Unable to search doctor!")
        
    mysqldb.close()
