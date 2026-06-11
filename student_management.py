import csv
students = []
while True:
    print("\n==== Student Management System ====")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Enter Student Name: ")
        roll_no = input("Enter Roll Number: ")
        students.append([name, roll_no])
        with open("students.csv","a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, roll_no]) 
        print("Student Added Successfully!")
    elif choice == "2":
        print("\nStudent List")
        for student in students:
            print("Name:",student[0],"|Roll No:",student[1])
    elif choice == "3":
        search_roll = input("Enter Roll Number: ")
        found = False
        for student in students:
            if student[1] == search_roll:
                print("Student Found!")
                print("Name:", student[0])
                print("Roll No:",student[1])
                found = True
        if found == False:
            print("Studet Not Found")
    elif choice =="4":
        delete_roll = input("Enter Roll Number to Delete:")
        found= False
        for student in students:
            if student[1] == delete_roll:
                students.remove(student)
                print("Student found!")
                print("Student Deleted Succssfully!")
                fount = True
                break
            if found == False:
                print("Student Not Found")       
    elif choice == "5":
        print("Thank You!")
        break
    else:
        print("Invalid Choice")