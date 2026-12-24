from pydantic import BaseModel, EmailStr, field_validator
from datetime import date
import re

class RegisterIn(BaseModel):
    login: str
    parol: str
    fio: str
    telefon: str
    pochta: EmailStr

    @field_validator("login")
    @classmethod
    def check_login(cls, v):
        if not re.fullmatch(r"[a-zA-Z0-9]{6,}", v):
            raise ValueError("Логин: латиница и цифры, не менее 6 символов")
        return v

    @field_validator("parol")
    @classmethod
    def check_parol(cls, v):
        if len(v) < 8:
            raise ValueError("Пароль: минимум 8 символов")
        return v

    @field_validator("fio")
    @classmethod
    def check_fio(cls, v):
        if not re.fullmatch(r"[А-Яа-яЁё\s]+", v):
            raise ValueError("ФИО: только кириллица и пробелы")
        return v

    @field_validator("telefon")
    @classmethod
    def check_telefon(cls, v):
        if not re.fullmatch(r"8\(\d{3}\)\d{3}-\d{2}-\d{2}", v):
            raise ValueError("Телефон: формат 8(XXX)XXX-XX-XX")
        return v

class LoginIn(BaseModel):
    login: str
    parol: str

class UserOut(BaseModel):
    id_polzovateli: int
    login: str
    fio: str
    roli_id: int
    class Config: from_attributes = True

class ZayavkaIn(BaseModel):
    kurs: str
    data_nachala: date
    sposob_oplaty: str

class StatusUpdateIn(BaseModel):
    status_id: int

class OtzivIn(BaseModel):
    koment: str
    zvezda: int