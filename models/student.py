class Student:

    def __init__(
        self,
        student_id: int,
        name: str,
        father_name: str,
        age: int,
        gender: str,
        email: str,
        phone_number: str,
        student_class: str,
        admission_date: str,
        status: bool = True,
    ):
        self.__student_id: int = student_id

        # Use setters so validation happens here
        self.name = name
        self.father_name = father_name
        self.age = age
        self.gender = gender
        self.email = email
        self.phone_number = phone_number
        self.student_class = student_class
        self.admission_date = admission_date
        self.status = status

    def __str__(self) -> str:
        return (
            f"Student ID: {self.__student_id}\n"
            f"Name: {self.__name}\n"
            f"Father Name: {self.__father_name}\n"
            f"Age: {self.__age}\n"
            f"Gender: {self.__gender}\n"
            f"Email: {self.__email}\n"
            f"Phone: {self.__phone_number}\n"
            f"Student Class: {self.__student_class}\n"
            f"Admission Date: {self.__admission_date}\n"
            f"Status: {'Active' if self.__status else 'Inactive'}"
        )

    def to_dict(self) -> dict:
        return {
            "student_id": self.__student_id,
            "name": self.__name,
            "father_name": self.__father_name,
            "age": self.__age,
            "gender": self.__gender,
            "email": self.__email,
            "phone_number": self.__phone_number,
            "student_class": self.__student_class,
            "admission_date": self.__admission_date,
            "status": self.__status,
        }

    @classmethod
    def from_dict(cls, item: dict) -> Student:

        return cls(
            student_id=item["student_id"],
            name=item["name"],
            father_name=item["father_name"],
            age=item["age"],
            gender=item["gender"],
            email=item["email"],
            phone_number=item["phone_number"],
            student_class=item["student_class"],
            admission_date=item["admission_date"],
            status=item["status"],
        )

    # -------------------------
    # student_id (Read Only)
    # -------------------------
    @property
    def student_id(self) -> int:
        return self.__student_id

    # -------------------------
    # Name
    # -------------------------
    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str):
        if not value.strip():
            raise ValueError("Name cannot be empty")

        self.__name = value

    # -------------------------
    # Father Name
    # -------------------------
    @property
    def father_name(self) -> str:
        return self.__father_name

    @father_name.setter
    def father_name(self, value: str):
        if not value.strip():
            raise ValueError("Father name cannot be empty")

        self.__father_name = value

    # -------------------------
    # Age
    # -------------------------
    @property
    def age(self) -> int:
        return self.__age

    @age.setter
    def age(self, value: int):
        if value <= 0:
            raise ValueError("Age must be greater than zero")

        self.__age = value

    # -------------------------
    # Gender
    # -------------------------
    @property
    def gender(self) -> str:
        return self.__gender

    @gender.setter
    def gender(self, value: str):

        if value.lower() not in ("male", "female"):
            raise ValueError("Gender must be male or female")

        self.__gender = value.capitalize()

    # -------------------------
    # Email
    # -------------------------
    @property
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, value: str):

        if "@" not in value:
            raise ValueError("Invalid email address")

        self.__email = value

    # -------------------------
    # Phone Number
    # -------------------------
    @property
    def phone_number(self) -> str:
        return self.__phone_number

    @phone_number.setter
    def phone_number(self, value: str):

        if len(value) < 10:
            raise ValueError("Invalid phone number")

        self.__phone_number = value

    # -------------------------
    # Student Class
    # -------------------------
    @property
    def student_class(self) -> str:
        return self.__student_class

    @student_class.setter
    def student_class(self, value: str):

        if not value.strip():
            raise ValueError("Class cannot be empty")

        self.__student_class = value

    # -------------------------
    # Admission Date
    # -------------------------
    @property
    def admission_date(self) -> str:
        return self.__admission_date

    @admission_date.setter
    def admission_date(self, value: str):
        self.__admission_date = value

    # -------------------------
    # Status
    # -------------------------
    @property
    def status(self) -> bool:
        return self.__status

    @status.setter
    def status(self, value: bool):

        if not isinstance(value, bool):
            raise ValueError("Status must be True or False")

        self.__status = value
