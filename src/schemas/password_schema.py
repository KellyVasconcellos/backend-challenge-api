from pydantic import BaseModel, field_validator

import re

class PasswordSchema(BaseModel):
    password: str

    @field_validator('password')
    def validate_password(cls, password_value: str) -> str:
        if len(password_value) < 9 or " " in password_value:
            raise ValueError("Senha deve ter 9 ou mais caracteres e não conter espaços")

        pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^&*()\-+])[a-zA-Z0-9!@#$%^&*()\-+]+$"
        if not re.match(pattern, password_value):
            raise ValueError("A senha deve conter ao menos um dígito, uma letra minúscula, "
                             "uma letra maiúscula e um caractere especial: !@#$%^&*()-+")

        if len(password_value) != len(set(password_value)):
            raise ValueError("Não deve possuir caracteres repetidos")

        return password_value
