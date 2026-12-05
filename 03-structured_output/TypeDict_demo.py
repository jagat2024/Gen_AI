from typing import TypedDict
class Person(TypedDict):
    name:str
    age: int
new_person=Person={'name':"jagat","age":22}
print(new_person)