from fastapi import APIRouter
from pydantic import BaseModel, Field
from src.schemas.password_schema import PasswordSchema

import logging

logger = logging.getLogger()

router = APIRouter()

class PasswordRequest(BaseModel):
    password: str = Field(..., description="A senha a ser validada", examples=["AbTp9!fok"])

@router.post("/validate",
             response_model=bool,
             tags=["Validation"],
             summary="Valida os requisitos de segurança de uma senha")
def check_password(request: PasswordRequest):
    try:
        PasswordSchema(password=request.password)
        logger.info("Validação concluída com sucesso.")

        return True

    except ValueError as e:
        logger.warning(f"Falha na validação: {str(e)}")
        return False
