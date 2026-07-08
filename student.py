class Student:
    def __init__(self, student_id, name, age, course, city, phone, email):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.city = city
        self.phone = phone
        self.email = email

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "city": self.city,
            "phone": self.phone,
            "email": self.email
        }