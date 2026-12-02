from pydantic import BaseModel, EmailStr


class Metadata(BaseModel):
    user_email: EmailStr