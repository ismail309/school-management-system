from abc import ABC, abstractmethod


class Person(ABC):

    def __init__(
        self,
        name: str,
        father_name: str,
        age: int,
        gender: str,
        email: str,
        phone_number: str,
    ):
        # Use setters so validation happens here
        self.name = name
        self.father_name = father_name
        self.age = age
        self.gender = gender
        self.email = email
        self.phone_number = phone_number

    @abstractmethod
    def __str__(self) -> str:
        pass

    def to_dict(self) -> dict:
        pass

    @classmethod
    @abstractmethod
    def from_dict(cls, item: dict) -> Person:
        pass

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
