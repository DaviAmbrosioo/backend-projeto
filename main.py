from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)
@app.get("/")
def health_check():
    return {
"sistema": "API Backend",
"status": "online",
"versao": "1.0.0"
}
@app.get("/usuario/perfil")
def get_user_profile():
    return {
"id": 12345,
"username": "admin_master",
"permissoes": ["admin", "editor"]
}
