"""
Topic: Classes, Objects, __init__, Attributes and Methods
---------------------------------------------------------
Class  = blueprint (e.g. "Student" design).
Object = an instance built from that blueprint (e.g. student Suresh).

Syntax:
    class ClassName:
        class_attr = value                 # shared by ALL objects

        def __init__(self, a, b):          # constructor: runs on ClassName(...)
            self.a = a                     # instance attribute: unique per object

        def method(self):                  # instance method
            return self.a

self = reference to the current object. Python passes it automatically:
obj.method()  is the same as  ClassName.method(obj)
"""


class Student:
    # 1. Class attribute: one copy, shared by all objects
    college = "ABC University"
    count = 0

    # 2. Constructor
    def __init__(self, name, roll, marks):
        self.name = name        # instance attributes
        self.roll = roll
        self.marks = marks
        Student.count += 1      # update the shared class attribute

    # 3. Instance methods
    def display(self):
        print(f"{self.roll}: {self.name} ({self.marks}) - {self.college}")

    def is_pass(self):
        return self.marks >= 40


# 4. Creating objects
s1 = Student("Suresh", 1, 85)
s2 = Student("Amit", 2, 35)

s1.display()                    # 1: Suresh (85) - ABC University
s2.display()                    # 2: Amit (35) - ABC University
print(s1.is_pass(), s2.is_pass())   # True False

# 5. Accessing and modifying attributes
print(s1.name)                  # Suresh
s1.marks = 90                   # modify
s1.city = "Ahmedabad"           # add a new attribute to THIS object only
print(s1.marks, s1.city)        # 90 Ahmedabad
# print(s2.city)                # AttributeError

# 6. Class attribute is shared
print(Student.count)            # 2
print(s1.college, s2.college)   # ABC University ABC University
Student.college = "ABC University"        # change for all
print(s1.college, s2.college)   # ABC University ABC University

# 7. Assigning via an object creates an instance attribute (shadows the class one)
s1.college = "Other"
print(s1.college, s2.college)   # Other ABC University

# 8. Inspecting objects
print(type(s1))                 # <class '__main__.Student'>
print(isinstance(s1, Student))  # True
print(s2.__dict__)              # {'name': 'Amit', 'roll': 2, 'marks': 35}
print(hasattr(s1, "city"), getattr(s2, "name"))   # True Amit

# 9. obj.method() == Class.method(obj)
Student.display(s2)             # 2: Amit (35) - ABC University

# 10. Deleting
del s1.city
del s2                          # removes the name; object freed when unreferenced
