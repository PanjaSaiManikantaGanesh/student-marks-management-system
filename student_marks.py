"""A simple command-line Student Marks Management System."""

def calculate_grade(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 80:
        return "B"
    if percentage >= 70:
        return "C"
    if percentage >= 60:
        return "D"
    return "F"


def get_student_result(name, marks):
    if not name.strip():
        raise ValueError("Student name cannot be empty.")
    if not marks:
        raise ValueError("Enter marks for at least one subject.")
    if any(mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Marks must be between 0 and 100.")

    total = sum(marks)
    percentage = total / len(marks)
    return {
        "name": name.strip(),
        "total": total,
        "percentage": percentage,
        "grade": calculate_grade(percentage),
        "result": "Pass" if all(mark >= 35 for mark in marks) else "Fail",
    }


def main():
    print("Student Marks Management System")
    name = input("Enter student name: ").strip()

    try:
        count = int(input("Enter number of subjects: "))
        if count <= 0:
            raise ValueError("Number of subjects must be greater than zero.")

        marks = []
        for subject in range(1, count + 1):
            mark = float(input(f"Enter marks for subject {subject}: "))
            if not 0 <= mark <= 100:
                raise ValueError("Marks must be between 0 and 100.")
            marks.append(mark)

        result = get_student_result(name, marks)
        print("\n--- Student Result ---")
        print(f"Name: {result['name']}")
        print(f"Total: {result['total']:g}")
        print(f"Percentage: {result['percentage']:.2f}%")
        print(f"Grade: {result['grade']}")
        print(f"Result: {result['result']}")
    except ValueError as error:
        print(f"Input error: {error}")


if __name__ == "__main__":
    main()
