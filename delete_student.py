import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Baranch@123",
    database="student_db"
)


def Delete_Student():

    student_id = int(input("Enter Student ID to delete: "))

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
        print("Student Name:", student[1])

        confirm = input("Are you sure you want to delete? (yes/no): ")

        if confirm.lower() == "yes":

            query = "DELETE FROM students WHERE student_id = %s"

            cursor.execute(query, (student_id,))

            connection.commit()

            print("Student deleted successfully.")

        else:
            print("Delete operation cancelled.")
