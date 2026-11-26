import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Baranch@123",
    database="student_db"
)


def View_Student():
    query = "SELECT * FROM students"
    cursor = connection.cursor()
    cursor.execute(query)

    students = cursor.fetchall()

    if len(students) == 0:
        print("No student records found.")

    else:
        print("\nStudent Records")
        print("-" * 50)

        for student in students:
            print("ID:", student[0])
            print("Name:", student[1])
            print("Age:", student[2])
            print("Department:", student[3])
            print("-" * 50)
