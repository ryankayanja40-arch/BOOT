# Initialize an empty list to store student records
# Each student is a dictionary: {'id', 'name', 'grade', 'age', 'stream'}
students_list = []

def display_menu():
    """Prints the navigation menu for the user."""
    print("\n--- STUDENT REGISTRY SYSTEM ---")
    print("1. Add Student")
    print("2. Delete Student")
    print("3. List All Students")
    print("4. Update Student Information")
    print("5. Exit")
    print("-------------------------------")

def add_student():
    """Collects all details and appends a new student to the list."""
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    grade = input("Enter Student Grade: ")
    age = input("Enter Student Age: ")      # New Field
    stream = input("Enter Student Stream: ") # New Field
    
    # Create the dictionary with the new fields included
    new_student = {
        "id": student_id,
        "name": name,
        "grade": grade,
        "age": age,
        "stream": stream
    }
    
    students_list.append(new_student)
    print(f"Student '{name}' added to {stream} stream successfully!")

def delete_student():
    """Removes a student record based on their unique ID."""
    target_id = input("Enter the ID of the student to delete: ")
    global students_list
    
    # Filter the list to exclude the matching ID
    original_count = len(students_list)
    students_list = [s for s in students_list if s["id"] != target_id]
    
    if len(students_list) < original_count:
        print(f"Student with ID {target_id} has been removed.")
    else:
        print("Error: Student ID not found.")

def list_students():
    """Displays all students in a formatted list."""
    if not students_list:
        print("The registry is currently empty.")
        return

    print("\n" + "="*60)
    print(f"{'ID':<10} {'Name':<20} {'Age':<5} {'Grade':<10} {'Stream':<10}")
    print("-" * 60)
    
    # Iterate and print each student's data
    for s in students_list:
        print(f"{s['id']:<10} {s['name']:<20} {s['age']:<5} {s['grade']:<10} {s['stream']:<10}")
    print("="*60)

def update_student():
    """Allows the user to update specific fields for an existing student."""
    target_id = input("Enter the ID of the student to update: ")
    
    for student in students_list:
        if student["id"] == target_id:
            print(f"Updating record for {student['name']}. Leave blank to keep current value.")
            
            # Temporary storage for new inputs
            name = input(f"New Name [{student['name']}]: ")
            age = input(f"New Age [{student['age']}]: ")
            grade = input(f"New Grade [{student['grade']}]: ")
            stream = input(f"New Stream [{student['stream']}]: ")
            
            # Only update if the user typed something
            if name: student["name"] = name
            if age: student["age"] = age
            if grade: student["grade"] = grade
            if stream: student["stream"] = stream
                
            print("Student information updated successfully!")
            return
            
    print("Student ID not found.")

def main():
    """The main execution loop."""
    while True:
        display_menu()
        choice = input("Select an option (1-5): ")
        
        if choice == '1':
            add_student()
        elif choice == '2':
            delete_student()
        elif choice == '3':
            list_students()
        elif choice == '4':
            update_student()
        elif choice == '5':
            print("Shutting down system. Goodbye!")
            break
        else:
            print("Invalid selection. Please enter a number between 1 and 5.")

# Run the program
if __name__ == "__main__":
    main()