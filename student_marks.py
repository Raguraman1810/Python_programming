def calculate_average(marks):
    return sum(marks) / len(marks)

def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 75:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "D"

def main():
    students = {}

    n = int(input("Enter number of students: "))

    for _ in range(n):
        name = input("Enter student name: ")
        marks = list(map(int, input("Enter marks (space separated): ").split()))
        students[name] = marks

    print("\nStudent Report")
    print("-" * 30)

    for name, marks in students.items():
        avg = calculate_average(marks)
        grade = get_grade(avg)
        print(f"{name} | Average: {avg:.2f} | Grade: {grade}")

if __name__ == "__main__":
    main()
