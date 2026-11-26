import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Baranch@123",
    database="student_db"
)


def Add_Student():
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    department = input("Enter department: ")

    query = """
    INSERT INTO students(name, age, department)
    VALUES (%s, %s, %s)
    """
    cursor = connection.cursor()
    cursor.execute(query, (name, age, department))
    connection.commit()

    print("Student added successfully")
