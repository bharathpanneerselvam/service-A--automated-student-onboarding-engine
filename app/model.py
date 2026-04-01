from pydantic import BaseModel, EmailStr
from typing import Optional

class Student(BaseModel):
    student_id: str
    first_name: str
    last_name: str
    email: Optional[EmailStr]
    gpa: Optional[float]