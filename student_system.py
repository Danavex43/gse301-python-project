# Task 1.1 - Example variables for a single student
student_name = "Yusuf Adeoye"            # string
matric_number = "23/70JC093"            # string
age = 20                                # int
cgpa = 3.45                             # float
is_active = True                        # boolean
courses_registered = ["Python", "Math"] # list of strings
grades = {"Python": "A", "Statistics": "B"}  # dict: course -> grade

# print to check
print(f"{student_name} | {matric_number} | Age: {age} | CGPA: {cgpa} | Active: {is_active}")
print("Courses:", courses_registered)
print("Grades:", grades)

# Task 1.2 - Store 5 student profiles
students = []  # list of student dictionaries

# Sample five students
students.append({
    "name": "Rasheed Fatia",
    "matric": "23/60AC389",
    "age": 22,
    "cgpa": 4.81,
    "is_active": True,
    "courses": ["ELE567", "Data Science", "Statistics"],
    "grades": {"ELE567": "A", "Data Science": "A", "Statistics": "B"}
})

students.append({
    "name": "Yusuf Adeoye",
    "matric": "23/70JC093",
    "age": 21,
    "cgpa": 3.45,
    "is_active": True,
    "courses": ["Python", "Statistics"],
    "grades": {"Python": "B", "Statistics": "C"}
})

students.append({
    "name": "Moses Oyedele",
    "matric": "23/40MY123",
    "age": 23,
    "cgpa": 2.98,
    "is_active": True,
    "courses": ["Math", "Physics"],
    "grades": {"Math": "C", "Physics": "B"}
})

students.append({
    "name": "Timi Abidoye",
    "matric": "23/12TA777",
    "age": 20,
    "cgpa": 4.10,
    "is_active": False,
    "courses": ["Python", "Algorithms"],
    "grades": {"Python": "A", "Algorithms": "B"}
})

students.append({
    "name": "Nimah Nina",
    "matric": "23/88NN009",
    "age": 19,
    "cgpa": 3.70,
    "is_active": True,
    "courses": ["Statistics", "Data Science"],
    "grades": {"Statistics": "A", "Data Science": "B"}
})

# Set of unique courses across all students
unique_courses = set()
for s in students:
    unique_courses.update(s["courses"])

# Tuple for fixed department info
department_info = ("Religion Department", "Faculty of Technology", 2025)

# quick checks
print("Total students:", len(students))
print("Unique courses:", unique_courses)
print("Department info:", department_info)

# Task 2.1 - grade_from_score and feedback with MATCH CASE
def grade_from_score(score: float) -> str:
    if score < 0 or score > 100:
        return "Invalid"
    if score >= 70:
        return "A"
    elif score >= 60:
        return "B"
    elif score >= 50:
        return "C"
    elif score >= 40:
        return "D"
    elif score >= 30:
        return "E"
    else:
        return "F"

def grade_feedback(grade: str) -> None:
    match grade:
        case "A":
            print("Excellent work! Keep it up 🎉")
        case "B":
            print("Very good — you're doing well 👍")
        case "C":
            print("Good, but there's room to improve.")
        case "D":
            print("Pass, but consider extra study.")
        case "E":
            print("Barely passing — study more.")
        case "F":
            print("Failed — seek help and try again.")
        case _:
            print("Invalid grade input.")

# Example:
score = 83
g = grade_from_score(score)
print(score, "=>", g)
grade_feedback(g)

# Task 2.2 - input conversion + validation
def get_valid_age(prompt="Enter age: "):
    while True:
        raw = input(prompt).strip()
        try:
            a = int(raw)
        except ValueError:
            print("Please enter a valid integer for age.")
            continue
        if 16 <= a <= 40:
            return a
        else:
            print("Age must be between 16 and 40.")

def get_valid_cgpa(prompt="Enter CGPA: "):
    while True:
        raw = input(prompt).strip()
        try:
            c = float(raw)
        except ValueError:
            print("Please enter a valid number for CGPA.")
            continue
        if 0.0 <= c <= 5.0:
            return c
        else:
            print("CGPA must be between 0.0 and 5.0.")

# Task 3.1 - slicing
assignment_scores = [56, 78, 90, 45, 88, 92, 70, 61, 83, 77]

top_3 = sorted(assignment_scores, reverse=True)[:3]
last_5 = assignment_scores[-5:]
every_other = assignment_scores[::2]

print("Scores:", assignment_scores)
print("Top 3:", top_3)
print("Last 5:", last_5)
print("Every other:", every_other)

# Task 3.2 - set operations
set_pass = {"Rasheed Fatia", "Yusuf Adeoye", "Nimah Nina", "Ibrahim Musa"}
set_merit = {"Rasheed Fatia", "Timi Abidoye", "Nimah Nina"}

intersection = set_pass & set_merit
union = set_pass | set_merit
difference = set_pass - set_merit

print("Passed & Merit:", intersection)
print("All distinct:", union)
print("Passed but not merit:", difference)

# Task 4 - eligibility checker
def is_eligible_for_graduation(student: dict) -> tuple[bool, str]:
    cgpa_ok = student.get("cgpa", 0) >= 2.5
    outstanding = student.get("outstanding_courses", 0)
    no_outstanding = outstanding == 0
    active = bool(student.get("is_active", False))

    if cgpa_ok and no_outstanding and active:
        return True, f"{student['name']} is eligible for graduation."

    reasons = []
    if not cgpa_ok:
        reasons.append(f"CGPA {student.get('cgpa','N/A')} < 2.5")
    if not no_outstanding:
        reasons.append(f"{outstanding} outstanding courses")
    if not active:
        reasons.append("Not active")

    return False, f"{student['name']} is not eligible: " + ", ".join(reasons)

def view_all_students(students_list):
    print("\nList of Students:")
    for i, s in enumerate(students_list, 1):
        print(f"{i}. {s['name']} (Matric: {s['matric']})")

def add_new_student(students_list):
    name = input("Enter name: ").strip()
    matric = input("Enter matric number: ").strip()
    age = get_valid_age("Enter age: ")
    cgpa = get_valid_cgpa("Enter CGPA: ")
    is_active_input = input("Is the student active (yes/no): ").strip().lower()
    is_active = True if is_active_input in ("yes", "y") else False
    courses_input = input("Enter courses (comma separated): ").strip()
    courses = [c.strip() for c in courses_input.split(",") if c.strip()]
    student = {
        "name": name,
        "matric": matric,
        "age": age,
        "cgpa": cgpa,
        "is_active": is_active,
        "courses": courses,
        "grades": {},
        "outstanding_courses": 0
    }
    students_list.append(student)
    print("Student record added successfully.")

def find_top_performer(students_list):
    if not students_list:
        print("No students available.")
        return
    top = max(students_list, key=lambda s: s.get("cgpa", 0))
    print("\nTop Performer:")
    print("Name:", top["name"])
    print("Matric:", top["matric"])
    print("CGPA:", top["cgpa"])
    print("Courses:", top["courses"])

def main_menu(students_list):
    while True:
        print("\n" + "="*40)
        print("Student Academic Performance System")
        print("="*40)
        print("1. View all students")
        print("2. Add new student")
        print("3. Check eligibility for graduation")
        print("4. Find top performer")
        print("5. Exit")
        choice = input("Enter your choice: ").strip()
        match choice:
            case "1":
                view_all_students(students_list)
            case "2":
                add_new_student(students_list)
            case "3":
                name = input("Enter student name to check: ").strip()
                found = next((s for s in students_list if s["name"].lower() == name.lower()), None)
                if found:
                    ok, msg = is_eligible_for_graduation(found)
                    print(msg)
                else:
                    print("Student not found.")
            case "4":
                find_top_performer(students_list)
            case "5":
                print("Exiting the system... Goodbye!")
                break
            case _:
                print("Invalid choice. Please enter 1-5.")

# Task 5 - nested score dicts
nested_scores = {
    "Rasheed Fatia": {"ELE567": 85, "Data Science": 90, "Statistics": 78},
    "Yusuf Adeoye": {"Python": 65, "Statistics": 70},
    "Nimah Nina": {"Statistics": 88, "Data Science": 91},
}

def compute_average_scores(nested):
    averages = {}
    for name, scores in nested.items():
        avg = sum(scores.values()) / len(scores) if scores else 0
        averages[name] = avg
    return averages

def students_above_70_all(nested):
    result = []
    for name, scores in nested.items():
        if scores and all(score > 70 for score in scores.values()):
            result.append(name)
    return result

averages = compute_average_scores(nested_scores)
above_70_all = students_above_70_all(nested_scores)
print("Averages:", averages)
print("Students >70 in all courses:", above_70_all)

def type_detector(value):
    match type(value):
        case int:
            return f"int: {value}"
        case float:
            return f"float: {value}"
        case list:
            return f"list of length {len(value)}: {value}"
        case dict:
            return f"dict with {len(value)} keys"
        case str:
            return f"str of length {len(value)}"
        case _:
            return f"Other type: {type(value).__name__}"

print(type_detector(10))
print(type_detector(3.14))
print(type_detector([1,2,3]))
print(type_detector({"a":1}))
print(type_detector("hello"))
