ALL_CGENDERS = [
    "Male",
    "Female",
]

ALL_COURSES = [
    "Software Engineering",
    "Data Science",
    "Web Development",
    "UX Design"
]

def validate_name(name, name_type):
    """Reusable function to validate if a name is non-empty and alphabetic."""
    if not name or not isinstance(name, str) or not name.strip():
        raise ValueError(f"The {name_type} cannot be empty.")
    
    # Simple check for alphabetic characters (allows spaces for multi-part names)
    if not all(c.isalpha() or c.isspace() for c in name.strip()):
        raise ValueError(f"The {name_type} must contain only letters and spaces.")
    return name.strip()


class Student:
    student_count = 0
    all_students = []

    def __init__(
        self, first_name, last_name, age, gender, student_id, course, instructor
    ):
        # Calls the setter methods, which apply validation
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.gender = gender
        self.student_id = student_id
        self.course = course
        self.instructor = instructor
        Student.student_count += 1
        Student.all_students.append(self)

    # --- First Name Validation ---
    @property
    def first_name(self):
        return self._first_name

    @first_name.setter
    def first_name(self, name_value):
        self._first_name = validate_name(name_value, "First Name")

    # --- Last Name Validation ---
    @property
    def last_name(self):
        return self._last_name

    @last_name.setter
    def last_name(self, name_value):
        self._last_name = validate_name(name_value, "Last Name")

    # --- Age Validation ---
    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, age_value):
        try:
            age_int = int(age_value)
        except (ValueError, TypeError):
            raise TypeError("Age must be a whole number.")

        if age_int >= 18:
            self._age = age_int
        else:
            raise ValueError(
                f"Student must be 18 or older to be admitted. Received age: {age_value}"
            )

    # --- Gender Validation ---
    @property
    def gender(self):
        return self._gender

    @gender.setter
    def gender(self, gender_value):
        if gender_value in ALL_CGENDERS:
            self._gender = gender_value
        else:
            raise ValueError(
                f"The Gender listed is not valid. Must be one of: {', '.join(ALL_CGENDERS)}. Received: {gender_value}"
            )

    # --- Course Validation ---
    @property
    def course(self):
        return self._course

    @course.setter
    def course(self, course):
        if course in ALL_COURSES:
            self._course = course
        else:
            raise ValueError(
                f"The Course listed is not offered yet. Received: {course}"
            )

    # --- Existing Methods ---
    @property
    def fullname(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def email(self):
        return f"{self.first_name.lower()}.{self.last_name.lower()}@student.moringaschool.com"

    @classmethod
    def total_students(cls):
        return f"The total number of students is: {cls.student_count}"

    @classmethod
    def student_list(cls):
        names_array = [
            f"{student.first_name} {student.last_name}" for student in cls.all_students
        ]
        return names_array

    @classmethod
    def student_list_2(cls):
        return [student.fullname for student in cls.all_students]

    @staticmethod
    def reverse_name(first_name, last_name):
        return f"{last_name} {first_name}"
        
    # --- New Method to Generate String Output (Class Method) ---
    @classmethod
    def generate_report_string(cls):
        """Generates a single string containing the report of all students."""
        report_lines = ["\n--- Student Enrollment Report ---"]
        
        if not cls.all_students:
            report_lines.append("No students enrolled yet.")
            return "\n".join(report_lines)

        for i, student in enumerate(cls.all_students, 1):
            report_lines.append(f"\n--- Student #{i} ({student.student_id}) ---")
            report_lines.append(f"Name: {student.fullname}")
            report_lines.append(f"Age: {student.age}")
            report_lines.append(f"Gender: {student.gender}")
            report_lines.append(f"Course: {student.course}")
            report_lines.append(f"Instructor: {student.instructor}")
            report_lines.append(f"Email: {student.email}")

        report_lines.append(f"\nTotal Enrolled: {cls.student_count}")
        report_lines.append("-----------------------------------")
        
        return "\n".join(report_lines)


# --- Example Usage (Creating Valid Student Objects) ---
# Previous student creation attempts that failed validation are commented out
student1 = Student(
    "Bradley", "Murimi", 40, "Male", "MSS-1234", "Software Engineering", "Fainus Mudahe"
)
student2 = Student(
    "Mariam",
    "Rashid",
    20,
    "Female",
    "MSS-1428",
    "Software Engineering",
    "Julius Mutindwa",
)
student3 = Student(
    "Fredrick",
    "Rangara",
    50,
    "Male",
    "MSS-1480",
    "Software Engineering",
    "Julius Mutindwa",
)
student4 = Student(
    "Adonis",
    "Pierre",
    30,
    "Male",
    "MSS-3445",
    "Data Science",
    "Julius Mutindwa",
)


# --- Generating the final string output ---
final_report = Student.generate_report_string()

print(final_report)