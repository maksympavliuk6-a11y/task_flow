from pydantic import BaseModel, Field, field_validator

no_spaces = lambda x : not ' ' in x

class UserCreation(BaseModel):
    name: str = Field(min_length=3, max_length=10)
    password: str = Field(min_length=5, max_length=8)

    @field_validator('name')
    def name_must_not_contain_spaces(cls, n):
        if no_spaces(n):
            return n
        raise Exception('Name must not contain spaces')

    @field_validator('password')
    def password_must_not_contain_spaces(cls, p):
        if no_spaces(p):
            return p
        raise Exception('Password must not contain spaces')


class TaskCreation(BaseModel):
    title: str = Field(min_length=2, max_length=15)
    description: str = Field(min_length=3, max_length=150)


