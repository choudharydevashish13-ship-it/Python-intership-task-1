# -------------------------------
# Student Management System (CLI)
# -------------------------------

# Global list to store student data
students = []

# Function to add a new student
def add_student():
    print("\n--- Add Student ---")
    
    # Taking input from user
    name = input("Enter name: ")
    age = input("Enter age: ")
    roll = input("Enter roll number: ")
    
    # Creating a dictionary for student
    student = {
        "name": name,
        "age": age,
        "roll": roll
    }
    
    # Adding student to list
    students.append(student)
    
    print("✅ Student added successfully!\n")


# Function to display all students
def view_students():
    print("\n--- Student List ---")
    
    # Check if list is empty
    if len(students) == 0:
        print("⚠️ No students found!\n")
        return
    
    # Loop through student list
    for index, student in enumerate(students):
        print(f"{index + 1}. Name: {student['name']}, Age: {student['age']}, Roll: {student['roll']}")
    
    print()


# Function to update student details
def update_student():
    print("\n--- Update Student ---")
    
    # Show students first
    view_students()
    
    try:
        index = int(input("Enter student number to update: ")) - 1
        
        # Validate index
        if 0 <= index < len(students):
            print("Enter new details:")
            
            # Update values
            students[index]["name"] = input("New name: ")
            students[index]["age"] = input("New age: ")
            students[index]["roll"] = input("New roll: ")
            
            print("✅ Student updated successfully!\n")
        else:
            print("❌ Invalid student number!\n")
    
    except ValueError:
        print("❌ Please enter a valid number!\n")


# Function to delete a student
def delete_student():
    print("\n--- Delete Student ---")
    
    # Show students
    view_students()
    
    try:
        index = int(input("Enter student number to delete: ")) - 1
        
        # Validate index
        if 0 <= index < len(students):
            students.pop(index)
            print("✅ Student deleted successfully!\n")
        else:
            print("❌ Invalid student number!\n")
    
    except ValueError:
        print("❌ Please enter a valid number!\n")


# Main menu function
def menu():
    while True:
        print("====== Student Management System ======")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        # Menu conditions
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("Exiting program... Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice! Try again.\n")


# Program entry point
if __name__ == "__main__":
    menu()
