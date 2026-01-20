from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Configuração de CORS
# Isso permite que o Frontend (React) consiga conversar com esse Backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rota 1: Health Check (Verificação de Saúde)
# Usada para saber se o servidor está online
@app.get("/")
def health_check():
    return {
        "sistema": "API Backend",
        "status": "online",
        "versao": "1.0.0"
    }

# Rota 2: Exemplo de Dados de Usuário
# Simulando o retorno de um perfil logado
@app.get("/usuario/perfil")
def get_user_profile():
    return {
        "id": 12345,
        "username": "admin_master",
        "email": "admin@projeto.com",
        "permissoes": ["admin", "editor"]
    }
