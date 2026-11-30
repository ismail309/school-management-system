import re
from datetime import datetime

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_NUMBER_RE = re.compile(r"^\+?[0-9]\d{6,14}$")
NAME_RE = re.compile(r"^[A-Za-z][A-Za-z\s'\-]*$")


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
