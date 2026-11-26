import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Baranch@123",
    database="student_db"
)


def Update_Student():

    student_id = int(input("Enter Student ID to update: "))

    # Check whether student exists
    cursor = connection.cursor()
    cursor.execute(
        "SELECT * FROM students WHERE student_id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    if student is None:
        print("Student not found.")

    else:
        print("Current Details:")
        print("Name:", student[1])
        print("Age:", student[2])
        print("Department:", student[3])

        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        department = input("Enter new department: ")

        query = """
        UPDATE students
        SET name = %s,
            age = %s,
            department = %s
        WHERE student_id = %s
        """

        values = (name, age, department, student_id)

        cursor.execute(query, values)
        connection.commit()

        print("Student updated successfully.")
