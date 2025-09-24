

students = []


def calculate_average(mark_list):

    return int(sum(mark_list) / len(mark_list))


def calculate_grade(avg):

    if avg > 90:

        return "A"
    
    elif avg >= 75 and avg < 90:

        return "B"
    
    elif avg >= 50 and avg < 75:

        return "C"
    
    else:

        return "Failed"


def add_student(students):

    try:

        rollno = int(input("Enter the roll number:"))

        for student in students:

            if student["roll"] == rollno:

                print("Roll number already exist.Please enter a unique roll number..!")

        namee = input("Enter the name:").strip()

        if namee == "":
            
            print("Name cannot  be empty")

        if not namee.replace(" ","").isalpha():

            print("Name must only contain letters..!")

        mark = []

        for i in range(3):

            marks = int(input("Enter the mark: "))

            if marks >= 0 and marks <= 100:

                mark.append(marks)

            else:

                print("Invalid mark")

                return

        avg = calculate_average(mark)

        grade = calculate_grade(avg)

        students.append({"roll":rollno,"name": namee,"marks":mark,"average":avg,"grade":grade})

        print("Student added successfully")

    except ValueError:

        print("Invalid Input")



def display_all(students):

    if not students:

        print("!!! No Students Record Available !!!")

        return

    print("\n====================== Student Records =====================")

    # print("\n")

    print(f"{'Roll':<6}{'Name':<15}{'Marks':<20}{'Average':<10}{'Grade':<6}")

    print("-" * 60)

    for student in students:

        mark_list = student["marks"]

        marks_str = ", ".join([str(mark) for mark in student['marks']])


        avg =  calculate_average(mark_list)

        grade = calculate_grade(avg)

        print(f"{student["roll"]:<6}{student["name"]:<15}{marks_str:<20}{avg:<10}{grade:<6}")

        print("-" * 60)



def search_student(students):

    if not students:

        print("!!! No Student Records Available !!!")

        return

    key = input("Enter the name or roll no: ")

    found = False

    for student in students:

        if str(student["roll"]) == key or student["name"].lower() == key.lower():

            print("\n")

            print("Student found")

            print("="* 15)

            print(f"Roll no: {student["roll"]}")

            print(f"Name: {student["name"]}")

            print(f"Marks: {student["marks"]}")

            print(f"Average mark: {student["average"]}")

            print(f"Grade: {student["grade"]}")

            print("="* 15)

            print("\n")

            found = True

    if found == False:

        print("Student not found")



def find_topper(students):

    if not students:

        print("!!! No Students Record Available !!!")

        return

    avg_list = []

    for student in students:

        avg_list.append(student["average"])

    high_score = max(avg_list)

    print("\nTopper of the Class ")

    for student in students:

        if student["average"] == high_score:

            print("="* 20)

            print(f"Roll no: {student["roll"]}")

            print(f"Name: {student["name"]}")

            print(f"Marks: {student["marks"]}")

            print(f"Average mark: {student["average"]}")

            print(f"Grade: {student["grade"]}")

            print("="* 20)

            print("\n")


def delete_student(students):

    if not students:

        print("!!! No Student Records Available !!!")

        return
    
    key = input("Enter roll no or name: ")

    for student in students:

        if int(key) == student["roll"] or key == student["name"]:

            students.remove(student)

    print("Student Removed Successfully")
            

def menu():

    while True:

        print("1.Add student")

        print("2.Display all")

        print("3.Search a student")

        print("4.Find topper")

        print("5.Delete student")

        print("6.Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:

            add_student(students)

        elif choice == 2:

            display_all(students)

        elif choice == 3:

            search_student(students)

        elif choice == 4:

            find_topper(students)

        elif choice == 5:

            delete_student(students)

        elif choice == 6:

            break

        else:

            print("Invalid choice")

menu()




              









