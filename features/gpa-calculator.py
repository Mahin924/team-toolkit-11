NAME = "GPA calculator"

def run():
    try:
        count = int(input("Number of courses: "))
        total_points = 0.0
        total_credits = 0.0

        for i in range(1, count + 1):
            credit = float(input(f"Course {i} credit: "))
            grade = float(input(f"Course {i} grade point (0-4): "))

            total_points += credit * grade
            total_credits += credit

    except ValueError:
        print("Invalid input.")
        return

    if total_credits == 0:
        print("No credits entered.")
        return

    print(f"Your GPA is {total_points / total_credits:.2f}")