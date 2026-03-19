import mysql.connector

mysqldb = mysql.connector.connect(host="localhost", user="root", password="", database="hospital_db")
mycursor = mysqldb.cursor()

try:
    mycursor.execute("""INSERT INTO DOCTOR VALUES
        (1, 'Dr. Amit Sharma', 'Cardiology', '9876543210', 15),
        (2, 'Dr. Priya Singh', 'Neurology', '9123456789', 10),
        (3, 'Dr. Rajesh Kumar', 'Orthopedics', '9988776655', 20),
        (4, 'Dr. Anjali Gupta', 'Pediatrics', '9765432109', 8)""")
    
    mycursor.execute("""INSERT INTO PATIENT VALUES
        (1, 'Rahul Verma', 45, 'Male', 'Heart Issue', 1),
        (2, 'Sneha Patel', 32, 'Female', 'Migraine', 2),
        (3, 'Arjun Rao', 28, 'Male', 'Fracture', 3),
        (4, 'Meera Joshi', 65, 'Female', 'Diabetes', 1),
        (5, 'Vikram Singh', 12, 'Male', 'Fever', 4),
        (6, 'Pooja Malhotra', 50, 'Female', 'Back Pain', 3)""")
    
    mysqldb.commit()
    print("Sample data inserted successfully...")
    
except:
    mysqldb.rollback()
    print("Error during sample data insertion!!")
    
mysqldb.close()
