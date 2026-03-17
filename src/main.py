from fastapi import FastAPI
from src.routes.password_routes import router as password_router


app = FastAPI(
    title='Password Validation API',
    description='API para validação de senhas conforme requisitos do desafio técnico.',
    version='1.0.0',
    openapi_tags=[{
        "name": "Validation",
        "description": "Endpoints relacionados à validação de regras de segurança."
    }]
)

app.include_router(password_router)
