def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 85:
        return "A"
    elif percentage >= 80:
        return "A-"
    elif percentage >= 75:
        return "B+"
    elif percentage >= 70:
        return "B"
    elif percentage >= 65:
        return "B-"
    elif percentage >= 60:
        return "C+"
    elif percentage >= 55:
        return "C"
    elif percentage >= 50:
        return "C-"
    elif percentage >= 45:
        return "D+"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

def get_grade_points(grade):
    grade_points = {
        "A+": 4.0,
        "A": 4.0,
        "A-": 3.7,
        "B+": 3.3,
        "B": 3.0,
        "B-": 2.7,
        "C+": 2.3,
        "C": 2.0,
        "C-": 1.7,
        "D+": 1.3,
        "D": 1.0,
        "F": 0.0
    }
    return grade_points.get(grade, 0.0)

def calculate_gpa(marks_list):
    total_points = 0
    total_credits = 0
    
    for marks, credits in marks_list:
        percentage = marks
        grade = calculate_grade(percentage)
        points = get_grade_points(grade)
        total_points += points * credits
        total_credits += credits
    
    if total_credits == 0:
        return 0.0
    
    return total_points / total_credits

def main():
    print("Tiffin Grades")
    print("=" * 40)
    
    while True:
        print("\nOptions:")
        print("1. Calculate grade from percentage")
        print("2. Calculate GPA from multiple marks")
        print("3. Exit")
        
        choice = input("\nEnter choice: ").strip()
        
        if choice == "1":
            try:
                percentage = float(input("Enter percentage: ").strip())
                if 0 <= percentage <= 100:
                    grade = calculate_grade(percentage)
                    print(f"\nPercentage: {percentage}%")
                    print(f"Grade: {grade}")
                    print(f"Grade Points: {get_grade_points(grade)}")
                else:
                    print("Percentage must be between 0 and 100")
            except ValueError:
                print("Invalid input")
        
        elif choice == "2":
            try:
                num_subjects = int(input("Number of subjects: ").strip())
                marks_list = []
                
                for i in range(num_subjects):
                    marks = float(input(f"Enter marks for subject {i+1} (percentage): ").strip())
                    credits = float(input(f"Enter credits for subject {i+1}: ").strip())
                    marks_list.append((marks, credits))
                
                gpa = calculate_gpa(marks_list)
                print(f"\nGPA: {gpa:.2f}")
                
                for i, (marks, credits) in enumerate(marks_list, 1):
                    grade = calculate_grade(marks)
                    print(f"Subject {i}: {marks}% = {grade} ({credits} credits)")
            
            except ValueError:
                print("Invalid input")
        
        elif choice == "3":
            break
        
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()

