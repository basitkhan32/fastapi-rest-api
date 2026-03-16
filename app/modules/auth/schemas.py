from pydantic import BaseModel, EmailStr, model_validator


class RegisterInput(BaseModel):
    name: str
    email: EmailStr
    age: int
    password: str
    confirm_password: str

    @model_validator(mode="after")
    def passwords_match(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self


class LoginInput(BaseModel):
    email: EmailStr
    password: str


class UpdatePasswordInput(BaseModel):
    email: EmailStr
    old_password: str
    new_password: str
