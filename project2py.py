def check_exam_eligibility():
    """Checks if a student is eligible for an exam."""
    print("=== Exam Eligibility Checker ===")

    required_attendance = 75  # in percentage
    required_score = 50       # minimum marks

    try:
        attendance = float(input("Enter your attendance percentage (0-100): "))
        score = float(input("Enter your previous exam score: "))

        # Input validation
        if not (0 <= attendance <= 100):
            print("❌ Invalid attendance. Please enter a value between 0 and 100.")
            return

        if attendance >= required_attendance and score >= required_score:
            print("\n🎉 Congratulations! You are ELIGIBLE for the exam.")
        else:
            print("\n❌ Sorry, you are NOT ELIGIBLE for the exam.")
            print("Reasons for ineligibility:")
            
            if attendance < required_attendance:
                print(f"- Your attendance is {attendance}%, but {required_attendance}% is required.")
            if score < required_score:
                print(f"- Your score is {score}, but a minimum of {required_score} is required.")

    except ValueError:
        print("❌ Invalid input! Please enter numbers only.")

if __name__ == "__main__":
    check_exam_eligibility()