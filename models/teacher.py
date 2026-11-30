from models.person import Person


class Teacher(Person):

    def __init__(
        self,
        teacher_id: int,
        name: str,
        father_name: str,
        age: int,
        gender: str,
        email: str,
        phone_number: str,
        joining_date: str,
        salary: int,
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
        self.__teacher_id = teacher_id

        # Use setters so validation happens here
        self.joining_date = joining_date
        self.salary = salary
        self.status = status

    def __str__(self) -> str:
        return (
            f"Teacher ID: {self.__teacher_id}\n"
            f"Name: {self.name}\n"
            f"Father Name: {self.father_name}\n"
            f"Age: {self.age}\n"
            f"Gender: {self.gender}\n"
            f"Email: {self.email}\n"
            f"Phone: {self.phone_number}\n"
            f"Joining Date: {self.__joining_date}\n"
            f"Salary: {self.__salary}\n"
            f"Status: {'Active' if self.__status else 'Inactive'}"
        )

    def to_dict(self) -> dict:
        return {
            "teacher_id": self.__teacher_id,
            "name": self.name,
            "father_name": self.father_name,
            "age": self.age,
            "gender": self.gender,
            "email": self.email,
            "phone_number": self.phone_number,
            "joining_date": self.__joining_date,
            "salary": self.__salary,
            "status": self.__status,
        }

    @classmethod
    def from_dict(cls, item: dict) -> Teacher:

        return cls(
            teacher_id=item["teacher_id"],
            name=item["name"],
            father_name=item["father_name"],
            age=item["age"],
            gender=item["gender"],
            email=item["email"],
            phone_number=item["phone_number"],
            salary=item["salary"],
            joining_date=item["joining_date"],
            status=item["status"],
        )

    # -------------------------
    # teacher_id (Read Only)
    # -------------------------
    @property
    def teacher_id(self) -> int:
        return self.__teacher_id

    # -------------------------
    # Teacher Class
    # -------------------------
    @property
    def salary(self) -> int:
        return self.__salary

    @salary.setter
    def salary(self, value: int):

        if value <= 0:
            raise ValueError("Salary must be greater than zero")

        self.__salary = value

    # -------------------------
    # Admission Date
    # -------------------------
    @property
    def joining_date(self) -> str:
        return self.__joining_date

    @joining_date.setter
    def joining_date(self, value: str):
        self.__joining_date = value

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
