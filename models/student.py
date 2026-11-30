from models.person import Person


class Student(Person):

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
        super().__init__(
            name,
            father_name,
            age,
            gender,
            email,
            phone_number,
        )
        self.__student_id = student_id

        # Use setters so validation happens here
        self.student_class = student_class
        self.admission_date = admission_date
        self.status = status

    def __str__(self) -> str:
        return (
            f"Student ID: {self.__student_id}\n"
            f"Name: {self.name}\n"
            f"Father Name: {self.father_name}\n"
            f"Age: {self.age}\n"
            f"Gender: {self.gender}\n"
            f"Email: {self.email}\n"
            f"Phone: {self.phone_number}\n"
            f"Student Class: {self.__student_class}\n"
            f"Admission Date: {self.__admission_date}\n"
            f"Status: {'Active' if self.__status else 'Inactive'}"
        )

    def to_dict(self) -> dict:
        return {
            "student_id": self.__student_id,
            "name": self.name,
            "father_name": self.father_name,
            "age": self.age,
            "gender": self.gender,
            "email": self.email,
            "phone_number": self.phone_number,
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
