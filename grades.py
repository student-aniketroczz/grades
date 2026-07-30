# Simple Grade Calculator

def get_grade(percentage):
    """Convert percentage to letter grade."""
    if percentage >= 90:
        return 'A'
    elif percentage >= 80:
        return 'B'
    elif percentage >= 70:
        return 'C'
    elif percentage >= 60:
        return 'D'
    else:
        return 'F'

def calculate_percentage(marks_obtained, total_marks):
    """Calculate percentage from marks."""
    if total_marks <= 0:
        return 0
    return (marks_obtained / total_marks) * 100

def main():
    print("=== Simple Grade Calculator ===\n")
    
    try:
        num_subjects = int(input("Enter number of subjects: "))
        if num_subjects <= 0:
            print("Number of subjects must be positive!")
            return
        
        total_marks_obtained = 0
        total_max_marks = 0
        
        for i in range(1, num_subjects + 1):
            print(f"\nSubject {i}:")
            obtained = float(input(f"  Marks obtained: "))
            max_marks = float(input(f"  Total marks: "))
            
            if obtained < 0 or max_marks <= 0:
                print("Invalid marks! Marks must be positive.")
                return
            if obtained > max_marks:
                print("Obtained marks cannot exceed total marks!")
                return
            
            total_marks_obtained += obtained
            total_max_marks += max_marks
        
        percentage = calculate_percentage(total_marks_obtained, total_max_marks)
        grade = get_grade(percentage)
        
        print(f"\n{'='*30}")
        print(f"Total Marks: {total_marks_obtained}/{total_max_marks}")
        print(f"Percentage: {percentage:.2f}%")
        print(f"Grade: {grade}")
        print(f"{'='*30}")
        
    except ValueError:
        print("Invalid input! Please enter numeric values.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
