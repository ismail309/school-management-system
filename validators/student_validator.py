import re
from datetime import datetime

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_NUMBER_RE = re.compile(r"^\+?[0-9]\d{6,14}$")
NAME_RE = re.compile(r"^[A-Za-z][A-Za-z\s'\-]*$")
STUDENT_MINIMUM_AGE = 3
STUDENT_MAXIMUM_AGE = 100

offered_classes = {
    # ---------- School: Primary ----------
    "NUR": "Nursery",
    "KG": "Kindergarten",
    "C1": "Class 1",
    "C2": "Class 2",
    "C3": "Class 3",
    "C4": "Class 4",
    "C5": "Class 5",
    # ---------- School: Middle ----------
    "C6": "Class 6",
    "C7": "Class 7",
    "C8": "Class 8",
    # ---------- School: Secondary (Matric) ----------
    "C9": "Class 9 (Matric Part I)",
    "C10": "Class 10 (Matric Part II)",
    # ---------- College: Intermediate (FSc/FA/ICS/ICom) ----------
    "FSC1": "FSc Pre-Engineering Part I",
    "FSC2": "FSc Pre-Engineering Part II",
    "FSCM1": "FSc Pre-Medical Part I",
    "FSCM2": "FSc Pre-Medical Part II",
    "ICS1": "ICS Part I",
    "ICS2": "ICS Part II",
    "FA1": "FA Part I",
    "FA2": "FA Part II",
    "ICOM1": "I.Com Part I",
    "ICOM2": "I.Com Part II",
    # ---------- College / University: Bachelors ----------
    "BCS": "BS Computer Science",
    "BSSE": "BS Software Engineering",
    "BSCS": "BS Computer Science (CS)",
    "BSIT": "BS Information Technology",
    "BSDS": "BS Data Science",
    "BSAI": "BS Artificial Intelligence",
    "BSCY": "BS Cybersecurity",
    "BSEE": "BS Electrical Engineering",
    "BSME": "BS Mechanical Engineering",
    "BSCE": "BS Civil Engineering",
    "BSCHE": "BS Chemical Engineering",
    "BSB": "BS Biology",
    "BSC": "BS Chemistry",
    "BSP": "BS Physics",
    "BSM": "BS Mathematics",
    "BSBT": "BS Biotechnology",
    "BSFT": "BS Food Technology",
    "BSEM": "BS Environmental Management",
    "BBA": "Bachelor of Business Administration",
    "BCOM": "Bachelor of Commerce",
    "BAE": "BA English",
    "BAU": "BA Urdu",
    "BAI": "BA Islamic Studies",
    "BAPS": "BA Political Science",
    "BAEcon": "BA Economics",
    "LLB": "Bachelor of Laws",
    "BPharm": "Bachelor of Pharmacy",
    "BDS": "Bachelor of Dental Surgery",
    "MBBS": "Bachelor of Medicine & Surgery",
    "MSCS": "Masters of Computer Science (MSCS)",
}


def validate_student_id(student_id: str) -> int:

    if not student_id:
        raise ValueError("Student ID is required")

    if not student_id.isdigit():
        raise ValueError("You must enter a valid student ID (+ve Numbers Only)!")

    student_id = int(student_id)

    if student_id <= 0:
        raise ValueError("You must enter a valid student ID (+ve Numbers Only)!")

    return student_id


def validate_name(name: str):
    if not name:
        raise ValueError("Name cannot be empty.")
    if not NAME_RE.fullmatch(name):
        raise ValueError("This is not a valid name.")

    return name


def validate_father_name(father_name: str):
    if not father_name:
        raise ValueError("Father name cannot be empty.")
    if not NAME_RE.fullmatch(father_name):
        raise ValueError("This is not a valid father name.")
    return father_name


def validate_age(age: int):
    if not age or not age.isdigit():
        raise ValueError("Please enter valid student age!")
    age = float(age)
    if not (STUDENT_MINIMUM_AGE <= age <= STUDENT_MAXIMUM_AGE):
        raise ValueError("Student age must be between 3 and 100.")

    return age


def validate_gender(gender: str):
    if str(gender).lower() not in ("male", "female"):
        raise ValueError("Please enter valid student gender (Male or Female)")
    return gender


def validate_email(email):
    email = str(email).lower()
    if not email:
        raise ValueError("Email address can't be empty!")
    if not EMAIL_RE.fullmatch(email):
        raise ValueError("Please enter a valid student eamil address.")

    return email


def validate_phone_number(phone_number):
    if not phone_number:
        raise ValueError("Student phone number can't be empty!")

    """Accept Pakistani local/international or general international E.164."""
    if not PHONE_NUMBER_RE.fullmatch(phone_number):
        raise ValueError("Please enter a valid student phone number!")
    return phone_number


def validate_student_class(student_class):
    student_class = str(student_class).upper()
    if student_class not in offered_classes:
        raise ValueError(
            "Invalid class. Please choose from: " + ", ".join(offered_classes)
        )
    return student_class


def validate_admission_date(admission_date: str) -> str:

    try:
        datetime.strptime(admission_date, "%d-%m-%Y")
        return admission_date

    except ValueError:
        raise ValueError("Invalid date. Please use DD-MM-YYYY (e.g. 02-05-2001).")


def validate_student_status(status):
    status = str(status).lower()
    if status not in ("active", "inactive"):
        raise ValueError("Please enter valid student status (Active or Inactive).")

    if status == "active":
        return True
    else:
        return False
