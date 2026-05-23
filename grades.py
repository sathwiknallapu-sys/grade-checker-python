def determine_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "Fail"
def check_subject_grades(subject_marks_dict):
    print(f"{'Subject':<15} | {'Marks':<5} | {'Grade'}")
    print("-" * 35)
    for subject, marks in subject_marks_dict.items():
        grade = determine_grade(marks)
        print(f"{subject:<15} | {marks:<5} | {grade}")
student_marks = {
    "Mathematics": 95,
    "Physics": 82,
    "Chemistry": 74,
    "English": 68,
    "History": 53,
    "Computer Sci": 42,
}
check_subject_grades(student_marks)