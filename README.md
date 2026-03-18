# Backend Challenge - FastAPI

## Indice

- [Sobre](#-sobre)
- [Tecnologias utilizadas](#tecnologias-utilizadas)
- [Design e Racional de Decisões](#-design-e-racional-de-decisões)
- [Premissas Assumidas](#-premissas-assumidas)
- [Como baixar o projeto](#-como-baixar-o-projeto)
- [Como executar o projeto](#-como-executar-o-projeto)

---

## 📖 Sobre

O **Backend Challenge - FastAPI** é uma API RESTful desenvolvida para validar a segurança e a complexidade de senhas com base em regras de negócio predefinidas (tamanho mínimo, presença de maiúsculas/minúsculas, caracteres especiais e ausência de repetições). 

O projeto foi construído com foco em **Clean Code**, princípios **SOLID**, alta coesão e baixo acoplamento, garantindo uma arquitetura extensível e uma suíte de testes robusta.

---
<a id="tecnologias-utilizadas"></a>
## 🛠️ Tecnologias utilizadas

* **Python 3.11+**
* **FastAPI:** Framework web assíncrono e de alta performance para construção de APIs.
* **Uvicorn:** Servidor ASGI utilizado para rodar a aplicação.
* **Pydantic V2:** Ferramenta para tipagem estática e validação de dados.
* **Pytest & HTTPX:** Frameworks utilizados para a construção e execução da suíte de testes automatizados (Unidade e Integração) através do `TestClient`.
* **Docker:** Containerização para isolamento de ambiente e facilidade de execução local.

---

## 🧠 Design e Racional de Decisões

Para atender aos critérios de avaliação estrutural e arquitetural, as seguintes decisões foram tomadas durante o desenvolvimento:

### 1. Design de API e Contratos (Pydantic)
Para garantir a integridade dos dados antes mesmo de atingirem a lógica da aplicação, criei um contrato estrito utilizando o `BaseModel` do Pydantic.

```python
    class PasswordRequest(BaseModel):
        password: str = Field(..., description="A senha a ser validada", examples=["AbTp9!fok"])
```

- Racional: Isso blinda a API contra payloads malformados. Caso o cliente envie um JSON inválido ou sem o campo password, o FastAPI automaticamente retorna um erro 422 Unprocessable Entity, sem a necessidade de escrever validações repetitivas com if/else no controlador.



### 2. Abstração, Desacoplamento e SOLID (SRP)
O princípio da Responsabilidade Única (SRP) foi aplicado separando a camada de roteamento (password_routes.py) da camada de regras de negócio (password_schema.py).
```python
    @router.post("/validate", response_model=bool, ...) # Metadados do Swagger omitidos
    def check_password(request: PasswordRequest):
        try:
            PasswordSchema(password=request.password)
            logger.info("Validação concluída com sucesso.")
            return True
        except ValueError as e:
            logger.warning(f"Falha na validação: {str(e)}")
            return False
```
- Racional: A rota atua apenas como uma orquestradora (Controller). Ela delega a responsabilidade de validação para o Schema e captura possíveis exceções (Padrão EAFP do Python). Isso reduz o acoplamento: se as regras de negócio mudarem no futuro, o arquivo de rotas não precisará ser modificado.



### 3. Coesão, Extensibilidade e Clean Code
Em vez de criar múltiplos loops para checar a complexidade da senha, consolidei a lógica utilizando Expressões Regulares (Regex) e estruturas de dados otimizadas.
```python
    # ... (outras validações omitidas) ...

    # Validação de complexidade com Regex (Coesão e Extensibilidade)
    pattern = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^&*()\-+])[a-zA-Z0-9!@#$%^&*()\-+]+$"
    if not re.match(pattern, password_value):
        raise ValueError("A senha deve conter ao menos um dígito, uma letra minúscula, "
                             "uma letra maiúscula e um caractere especial: !@#$%^&*()-+")

    # Validação de caracteres repetidos utilizando set() (Clean Code)
    if len(password_value) != len(set(password_value)):
        raise ValueError("Não deve possuir caracteres repetidos")

    return password_value
```
- Racional: O uso do set tira proveito de um recurso nativo do Python que não permite itens duplicados. Transformar a senha em um set e comparar o tamanho com a string original evita que a aplicação precise varrer a senha várias vezes em loops aninhados, tornando a validação muito mais performática e o código mais enxuto.



### 4. Estratégia de Testes (Unidade e Integração)

O projeto conta com uma pirâmide de testes utilizando pytest:

- Testes de Unidade (test_unit.py): Focam exclusivamente nas regras de negócio da classe PasswordSchema. Verificam comportamentos isolados (ex: falha ao não ter letra maiúscula, falha ao ter espaço, etc.).

- Testes de Integração (test_integration.py): Utilizam o TestClient para testar os contratos de ponta a ponta sem necessidade de rede externa. Eles garantem que a rota retorne os Status Codes corretos (200 OK, 422 Unprocessable Entity, 404 Not Found).

---

## 📌 Premissas Assumidas
Durante o desenvolvimento, algumas premissas foram adotadas para manter o escopo alinhado aos requisitos:

- Retorno Booleano Simples: Embora o código gere logs e exceções detalhadas do motivo da falha (ex: "A senha deve ter 9 ou mais caracteres"), a API assume a premissa de retornar apenas true ou false para o usuário final, conforme exigido no desafio. Os detalhes dos erros foram mantidos nos logs (logger.warning) para observabilidade interna.

- Caracteres Especiais Estritos: Assumiu-se que apenas a lista de caracteres fornecida no desafio (!@#$%^&*()-+) é considerada válida para a regra de "caracteres especiais", rejeitando outros símbolos não listados.

---
## 📂 Estrutura do Projeto
O projeto foi organizado em uma arquitetura modular, utilizando o padrão `src` layout para separar claramente o código da aplicação, as suítes de testes e os arquivos de configuração.
```text
.
├── src/
│   ├── main.py
│   ├── routes/
│   │   └── password_routes.py
│   └── schemas/
│       └── password_schema.py
├── tests/
│   ├── test_integration.py
│   └── test_unit.py
├── .gitignore
├── Dockerfile
├── requirements.txt
└── README.md
```
---

## 📥 Como baixar o projeto

Antes de executar, você precisa clonar o repositório para a sua máquina e acessar a pasta do projeto. No seu terminal, digite os seguintes comandos:

**1. Clonar o repositório:**
```bash
git clone https://github.com/KellyVasconcellos/backend-challenge-api.git
```

**2. Acessar a pasta do projeto:**
```bash
cd backend-challenge-api
```


## 📁 Como executar o Projeto

Você pode executar esta aplicação de duas formas: utilizando Docker (recomendado) ou configurando o ambiente localmente.

### 🐳 Opção 1: Rodando com Docker 
> **⚠️ Pré-requisito:** Certifique-se de que o aplicativo **Docker Desktop** esteja aberto e rodando na sua máquina antes de executar os comandos abaixo.

**1. Construir a imagem da aplicação:**
```bash
docker build -t password-api .
```

**2. Executar o container:**
```bash
docker run -p 8000:8000 password-api
```

**3. Acessando o Swagger UI (Documentação Interativa):**<br>
A aplicação conta com uma documentação interativa gerada automaticamente, facilitando o teste dos endpoints e servindo como um contrato claro e atualizado da API. <br>

Com o container rodando, acesse no seu navegador:<br>
👉 http://localhost:8000/docs

**4. Testando a API (via cURL):**
```bash
curl -X POST http://localhost:8000/validate \
     -H "Content-Type: application/json" \
     -d '{"password": "AbTp9!fok"}'
```

**5. Executando os testes automatizados dentro do Docker:**

**5.1 - Testes Unitários:**
```bash
docker run --rm password-api pytest tests/test_unit.py -v
```

**5.2 - Testes de Integração:**
```bash
docker run --rm password-api pytest tests/test_integration.py -v
```

**5.3 - Todos os testes:**
```bash
docker run --rm password-api pytest -v
```

### 💻 Opção 2: Rodando em Ambiente Local 
> **⚠️ Pré-requisito:** Certifique-se de ter o **Python 3.11+** instalado na sua máquina.

**1. Criar o ambiente virtual:**
```bash
python -m venv .venv
```

**2. Ativar o ambiente virtual:**

No Windows (PowerShell/CMD):
```bash
.venv\Scripts\activate
```

No Linux/Mac (Git Bash):
```bash
source .venv/bin/activate
```

**3. Instalar as dependências do projeto:**
```bash
pip install -r requirements.txt
```

**4. Iniciar o servidor local:**
```bash
uvicorn src.main:app --reload
```

**5. Testando a API (via cURL):**
```bash
curl -X POST http://localhost:8000/validate \
     -H "Content-Type: application/json" \
     -d '{"password": "AbTp9!fok"}'
```

**6. Acessando o Swagger UI (Documentação Interativa):**<br>
Com o servidor rodando, acesse no seu navegador:<br>
👉 http://localhost:8000/docs

**7. Executando os testes automatizados localmente:**<br>
Com o ambiente virtual ativado e as dependências instaladas, utilize o pytest no terminal:

**7.1 - Testes Unitários:**
```bash
pytest tests/test_unit.py -v
```

**7.2 - Testes de Integração:**
```bash
pytest tests/test_integration.py -v
```

**7.3 - Todos os testes:**
```bash
pytest -v
```

---

## 📬 Contato

Desenvolvido por **Kelly Vasconcellos**.<br>

Fique à vontade para entrar em contato comigo:

* **LinkedIn:** [Kelly Vasconcellos](https://www.linkedin.com/in/kellyvasconcellos/)
* **E-mail:** [kelly.h.vasconcellos@gmail.com]