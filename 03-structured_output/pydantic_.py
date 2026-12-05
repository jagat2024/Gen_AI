#pydantic is a data validation and data parsing kibrary inb python .it ensures thatb the data you workl with is correct ,structured and type safe
from pydantic import BaseModel
'''class Student(BaseModel):
    name:str 
new_student={'name':" jagat"}
student=Student(**new_student)
print(student)'''    
#Basic example (above)

#default values
'''
from pydantic import BaseModel
class Student(BaseModel):
    name:str ='Jagat'
new_student={}
student=Student(**new_student)
print(student)   '''

#optional fields
'''from pydantic import BaseModel
from typing import Optional
class Student(BaseModel):
    name:str = "jagat"
    age: Optional[int]=None
new_student={"name":"ankit","age":22}
Student= Student(**new_student)
print(Student.name)
print(Student.age)'''

#coerce: pydnaic tries to nderstand the data given by the user and create the data dictionary implicit data converstion : type versing
'''from pydantic import BaseModel
from typing import Optional
class Student(BaseModel):
    name:str = "jagat"
    age: Optional[int]=None
new_student={"name":"ankit","age":"22"} #here i have passed the age as string but pydantic is smart enopugh to understand the data type and convert it accordindly
Student= Student(**new_student)
print(Student.name)
print(Student.age)'''

#Built in validation 
'''from pydantic import BaseModel,EmailStr
from typing import Optional
class Student(BaseModel):
    name:str = "jagat"
    age: Optional[int]=None
    email: EmailStr
new_student={"name":"ankit","age":"22","email": "abs@gmail.com"} #if i dont use @siugn gmail.com pydantic raise the error pydantic_core._pydantic_core.ValidationError: 1 validation error for Student
#email value is not a valid email address: An email address must have an @-sign. [type=value_error, input_value='abs', input_type=str]
Student= Student(**new_student)
print(Student.name)
print(Student.age)
print(Student.email)'''


#field functions -> default values, constraints,description regex expression
'''from pydantic import BaseModel,EmailStr,Field
from typing import Optional
class Student(BaseModel):
    name:str = "jagat"
    age: Optional[int]=None
    email: EmailStr
    cgpa: float= Field(gt=0,le=10,default=6.7,description="this gives us the idea of marks the student have scored")
new_student={"name":"ankit","age":"22","email": "abs@gmail.com",'cgpa': 10} 
Student= Student(**new_student)
print(Student.name)
print(Student.age)
print(Student.email)
print(Student.cgpa)'''

#returns pydantic object -> covert to json/dict
from pydantic import BaseModel,EmailStr,Field
from typing import Optional
class Student(BaseModel):
    name:str = "jagat"
    age: Optional[int]=None
    email: EmailStr
    cgpa: float= Field(gt=0,le=10,default=6.7,description="this gives us the idea of marks the student have scored")
new_student={"name":"ankit","age":"22","email": "abs@gmail.com",'cgpa': 10} 
Student= Student(**new_student)
print(Student.name)
print(Student.age)
print(Student.email)
print(Student.cgpa)

student_json= Student.model_dump_json()
print(student_json)