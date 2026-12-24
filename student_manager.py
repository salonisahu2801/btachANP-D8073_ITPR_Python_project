import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "students.json"
SUBJECTS = ("Python", "SQL", "Excel", "PowerBI")

class StudentManager:
    def __init__(self):
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        if not DATA_FILE.exists():
            DATA_FILE.write_text("[]", encoding="utf-8")

    def _load(self):
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return []

    def _save(self, students):
        DATA_FILE.write_text(
            json.dumps(students, indent=4),
            encoding="utf-8"
        )

    @staticmethod
    def _calculate(student):
        total = sum(student[subject] for subject in SUBJECTS)
        average = total / len(SUBJECTS)
        percentage = (total / 400) * 100
        result = "Pass" if all(student[s] >= 40 for s in SUBJECTS) else "Fail"

        if result == "Fail":
            grade = "F"
        elif average >= 90:
            grade = "A+"
        elif average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B+"
        elif average >= 60:
            grade = "B"
        elif average >= 50:
            grade = "C"
        else:
            grade = "D"

        student.update({
            "total": total,
            "average": average,
            "percentage": percentage,
            "result": result,
            "grade": grade
        })
        return student

    def add_student(self, roll_no, name, branch, marks):
        students = self._load()
        student = {"roll_no": str(roll_no), "name": name, "branch": branch}
        student.update(marks)
        students.append(self._calculate(student))
        self._save(students)

    def get_all_students(self):
        return self._load()

    def find_student(self, roll_no):
        for student in self._load():
            if student["roll_no"] == str(roll_no):
                return student
        return None

    def update_marks(self, roll_no, marks):
        students = self._load()
        for student in students:
            if student["roll_no"] == str(roll_no):
                student.update(marks)
                self._calculate(student)
                self._save(students)
                return True
        return False

    def delete_student(self, roll_no):
        students = self._load()
        updated = [s for s in students if s["roll_no"] != str(roll_no)]
        if len(updated) == len(students):
            return False
        self._save(updated)
        return True

    def get_topper(self):
        students = self._load()
        return max(students, key=lambda s: s["percentage"]) if students else None

    def get_sorted_students(self):
        return sorted(
            self._load(),
            key=lambda s: s["percentage"],
            reverse=True
        )
